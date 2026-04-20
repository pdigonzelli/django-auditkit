"""Tests for auditkit models."""

import pytest
from django.db import models
from django.contrib.auth import get_user_model
from auditkit.models import TimestampModel, AuditModel


User = get_user_model()


class TestTimestampModel:
    """Tests for TimestampModel base class."""
    
    @pytest.fixture
    def timestamp_model(self):
        """Create a concrete TimestampModel for testing."""
        class TestModel(TimestampModel):
            name = models.CharField(max_length=100)
            
            class Meta:
                app_label = 'tests'
        
        return TestModel
    
    def test_timestamp_model_has_created_at(self, timestamp_model):
        """Test that TimestampModel has created_at field."""
        assert hasattr(timestamp_model, 'created_at')
        field = timestamp_model._meta.get_field('created_at')
        assert field.auto_now_add is True
    
    def test_timestamp_model_has_updated_at(self, timestamp_model):
        """Test that TimestampModel has updated_at field."""
        assert hasattr(timestamp_model, 'updated_at')
        field = timestamp_model._meta.get_field('updated_at')
        assert field.auto_now is True


class TestAuditModel:
    """Tests for AuditModel with user attribution."""
    
    @pytest.fixture
    def audit_model(self):
        """Create a concrete AuditModel for testing."""
        class TestAuditModel(AuditModel):
            name = models.CharField(max_length=100)
            
            class Meta:
                app_label = 'tests'
        
        return TestAuditModel
    
    def test_audit_model_has_created_by(self, audit_model):
        """Test that AuditModel has created_by field."""
        assert hasattr(audit_model, 'created_by')
        field = audit_model._meta.get_field('created_by')
        assert field.null is True
        assert field.blank is True
    
    def test_audit_model_has_updated_by(self, audit_model):
        """Test that AuditModel has updated_by field."""
        assert hasattr(audit_model, 'updated_by')
        field = audit_model._meta.get_field('updated_by')
        assert field.null is True
        assert field.blank is True
    
    def test_audit_model_has_deleted_at(self, audit_model):
        """Test that AuditModel has deleted_at field."""
        assert hasattr(audit_model, 'deleted_at')
        field = audit_model._meta.get_field('deleted_at')
        assert field.null is True
        assert field.blank is True
    
    def test_audit_model_has_deleted_by(self, audit_model):
        """Test that AuditModel has deleted_by field."""
        assert hasattr(audit_model, 'deleted_by')
        field = audit_model._meta.get_field('deleted_by')
        assert field.null is True
        assert field.blank is True
    
    def test_audit_model_inherits_timestamp_model(self, audit_model):
        """Test that AuditModel inherits from TimestampModel."""
        from auditkit.models import TimestampModel
        assert issubclass(audit_model, TimestampModel)
