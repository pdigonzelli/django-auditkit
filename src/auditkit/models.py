from __future__ import annotations

from typing import Any

from django.conf import settings
from django.db import models
from django.utils import timezone

from .managers import AllObjectsManager, SoftDeleteManager


class TimestampModel(models.Model):
    """Base abstract model with timestamps and optional soft-delete support."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True, db_index=True)

    objects = SoftDeleteManager()
    all_objects = AllObjectsManager()

    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        abstract = True

    @property
    def deleted(self) -> bool:
        return self.deleted_at is not None

    def soft_delete(self, *, commit: bool = True, **kwargs: Any) -> None:
        """Soft delete without user tracking. Accepts **kwargs for compatibility."""
        self.deleted_at = timezone.now()

        if commit:
            self.save(update_fields=["deleted_at", "updated_at"])

    def restore(self, *, commit: bool = True, **kwargs: Any) -> None:
        """Restore without user tracking. Accepts **kwargs for compatibility."""
        self.deleted_at = None

        if commit:
            self.save(update_fields=["deleted_at", "updated_at"])

    def hard_delete(self, using=None, keep_parents: bool = False):
        return super().delete(using=using, keep_parents=keep_parents)


class AuditModel(TimestampModel):
    """Abstract model with timestamps, optional soft-delete, and user tracking."""

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="%(class)s_created",
        null=True,
        blank=True,
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="%(class)s_updated",
        null=True,
        blank=True,
    )
    deleted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="%(class)s_deleted",
        null=True,
        blank=True,
    )

    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        abstract = True

    def soft_delete(self, *, user=None, commit: bool = True, **kwargs: Any) -> None:
        """Soft delete with user tracking."""
        self.deleted_at = timezone.now()
        self.deleted_by = user
        self.updated_by = user

        if commit:
            self.save(
                update_fields=["deleted_at", "deleted_by", "updated_at", "updated_by"]
            )

    def restore(self, *, user=None, commit: bool = True, **kwargs: Any) -> None:
        """Restore with user tracking."""
        self.deleted_at = None
        self.deleted_by = user
        self.updated_by = user

        if commit:
            self.save(
                update_fields=["deleted_at", "deleted_by", "updated_at", "updated_by"]
            )
