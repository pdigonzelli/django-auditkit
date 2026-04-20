"""Tests for auditkit managers."""

import pytest
from django.db import models
from auditkit.models import AuditModel
from auditkit.managers import SoftDeleteManager


class TestSoftDeleteManager:
    """Tests for SoftDeleteManager."""
    
    @pytest.fixture
    def managed_model(self):
        """Create a model with SoftDeleteManager for testing."""
        class TestManagedModel(AuditModel):
            name = models.CharField(max_length=100)
            
            class Meta:
                app_label = 'tests'
        
        return TestManagedModel
    
    def test_manager_returns_soft_delete_queryset(self, managed_model):
        """Test that manager returns SoftDeleteQuerySet."""
        from auditkit.querysets import SoftDeleteQuerySet
        queryset = managed_model.objects.all()
        assert isinstance(queryset, SoftDeleteQuerySet)
    
    def test_manager_has_all_with_deleted_method(self, managed_model):
        """Test that manager has all_with_deleted method."""
        assert hasattr(managed_model.objects, 'all_with_deleted')
    
    def test_manager_has_deleted_method(self, managed_model):
        """Test that manager has deleted method."""
        assert hasattr(managed_model.objects, 'deleted')
