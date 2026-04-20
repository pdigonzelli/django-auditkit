from __future__ import annotations

from django.db import models


class SoftDeleteQuerySet(models.QuerySet):
    def alive(self):
        return self.filter(deleted_at__isnull=True)

    def deleted(self):
        return self.filter(deleted_at__isnull=False)

    def hard_delete(self):
        return super().delete()

    def restore(self):
        for obj in self.deleted():
            obj.restore()
        return self

    def soft_delete(self):
        for obj in self.alive():
            obj.soft_delete()
        return self
