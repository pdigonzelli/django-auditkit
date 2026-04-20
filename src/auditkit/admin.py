from __future__ import annotations

from typing import Any, cast

from django.contrib import admin, messages
from django.contrib.admin.helpers import ACTION_CHECKBOX_NAME
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.utils.translation import gettext_lazy as _


class SoftDeleteStatusFilter(admin.SimpleListFilter):
    title = _("status")
    parameter_name = "soft_delete_status"

    def lookups(self, request, model_admin):
        return (
            ("active", _("Active")),
            ("deleted", _("Deleted (Soft)")),
            ("all", _("All")),
        )

    def queryset(self, request, queryset):
        if self.value() == "active":
            return queryset.filter(deleted_at__isnull=True)
        if self.value() == "deleted":
            return queryset.filter(deleted_at__isnull=False)
        return queryset

    def choices(self, changelist):
        for lookup, title in cast(list[tuple[str, str]], list(self.lookup_choices)):
            yield {
                "selected": self.value() == str(lookup),
                "query_string": changelist.get_query_string({self.parameter_name: lookup}),
                "display": title,
            }


class AuditAdminMixin:
    audit_fieldset_title = _("Audit")
    audit_fieldset_classes = ("collapse",)
    audit_readonly_fields = (
        "created_at",
        "updated_at",
        "deleted_at",
        "created_by",
        "updated_by",
        "deleted_by",
    )

    def get_readonly_fields(self, request, obj=None):
        readonly_fields = list(cast(Any, super()).get_readonly_fields(request, obj))
        for field in self.audit_readonly_fields:
            if hasattr(self.model, field) and field not in readonly_fields:
                readonly_fields.append(field)
        return tuple(readonly_fields)

    def get_fieldsets(self, request, obj=None):
        base_fieldsets = list(cast(Any, super()).get_fieldsets(request, obj))
        audit_fields = [field for field in self.audit_readonly_fields if hasattr(self.model, field)]
        if not audit_fields:
            return tuple(base_fieldsets)

        base_fieldsets.append(
            (
                self.audit_fieldset_title,
                {
                    "classes": self.audit_fieldset_classes,
                    "fields": tuple(audit_fields),
                },
            )
        )
        return tuple(base_fieldsets)


class SoftDeleteAdminMixin:
    list_filter = (SoftDeleteStatusFilter,)
    actions = ["restore_selected", "hard_delete_selected"]

    def get_queryset(self, request):
        admin_self = cast(Any, self)
        if hasattr(admin_self.model, "all_objects"):
            qs = admin_self.model.all_objects.get_queryset()
        else:
            qs = cast(Any, super()).get_queryset(request)

        ordering = admin_self.get_ordering(request)
        if ordering:
            qs = qs.order_by(*ordering)
        return qs

    def get_list_display(self, request):
        list_display = list(cast(Any, super()).get_list_display(request))
        if "deleted_status" not in list_display and hasattr(self.model, "deleted_at"):
            list_display.insert(0, "deleted_status")
        return tuple(list_display)

    @admin.display(description=_("Status"), ordering="deleted_at")
    def deleted_status(self, obj):
        if obj.deleted_at:
            return _("🗑️ Deleted")
        return _("✅ Active")

    @admin.action(description=_("Restore selected records"))
    def restore_selected(self, request, queryset):
        admin_self = cast(Any, self)
        restored_count = 0
        for obj in queryset.filter(deleted_at__isnull=False):
            if hasattr(obj, "deleted_by"):
                obj.restore(user=request.user)
            else:
                obj.restore()
            restored_count += 1

        if restored_count:
            admin_self.message_user(
                request,
                _("%(count)d record(s) restored successfully.") % {"count": restored_count},
                messages.SUCCESS,
            )
        else:
            admin_self.message_user(request, _("No deleted records selected."), messages.WARNING)

    @admin.action(description=_("Permanently delete selected records"))
    def hard_delete_selected(self, request, queryset):
        admin_self = cast(Any, self)
        if request.method == "POST" and "confirm_hard_delete" in request.POST:
            confirm_text = request.POST.get("confirm_hard_delete", "").strip()
            expected_text = _("HARD DELETE")

            if confirm_text != expected_text:
                admin_self.message_user(
                    request,
                    _("Confirmation text did not match. Deletion cancelled."),
                    messages.ERROR,
                )
                return

            deleted_count = queryset.count()
            queryset.delete()
            admin_self.message_user(
                request,
                _("%(count)d record(s) permanently deleted.") % {"count": deleted_count},
                messages.SUCCESS,
            )
            return HttpResponseRedirect(
                reverse(f"admin:{admin_self.opts.app_label}_{admin_self.opts.model_name}_changelist")
            )

        context = {
            **admin_self.admin_site.each_context(request),
            "title": _("Confirm Permanent Deletion"),
            "queryset": queryset,
            "count": queryset.count(),
            "opts": admin_self.opts,
            "action_checkbox_name": ACTION_CHECKBOX_NAME,
            "expected_confirmation": _("HARD DELETE"),
        }
        return render(request, "admin/soft_delete_hard_delete_confirmation.html", context)

    def delete_model(self, request, obj):
        if request.method == "POST" and "hard_delete" in request.POST:
            obj.delete()
        else:
            if hasattr(obj, "deleted_by"):
                obj.soft_delete(user=request.user)
            else:
                obj.soft_delete()

    def delete_queryset(self, request, queryset):
        for obj in queryset:
            if hasattr(obj, "deleted_by"):
                obj.soft_delete(user=request.user)
            else:
                obj.soft_delete()
