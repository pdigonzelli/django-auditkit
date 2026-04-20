"""Tests for auditkit admin mixins."""

import pytest
from unittest.mock import Mock, MagicMock
from auditkit.admin import AuditAdminMixin, SoftDeleteAdminMixin


class TestAuditAdminMixin:
    """Tests for AuditAdminMixin."""
    
    def test_mixin_has_get_readonly_fields_method(self):
        """Test that mixin has get_readonly_fields method."""
        assert hasattr(AuditAdminMixin, 'get_readonly_fields')
    
    def test_mixin_adds_audit_fields_to_readonly(self):
        """Test that mixin adds audit fields to readonly_fields."""
        # Create a mock admin class
        class MockAdmin(AuditAdminMixin):
            readonly_fields = ('name',)
        
        admin_instance = MockAdmin()
        
        # Mock request and obj
        request = Mock()
        obj = Mock()
        
        # Get readonly fields
        readonly_fields = admin_instance.get_readonly_fields(request, obj)
        
        # Should include original fields plus audit fields
        assert 'name' in readonly_fields
        assert 'created_at' in readonly_fields
        assert 'updated_at' in readonly_fields
        assert 'created_by' in readonly_fields
        assert 'updated_by' in readonly_fields


class TestSoftDeleteAdminMixin:
    """Tests for SoftDeleteAdminMixin."""
    
    def test_mixin_has_soft_delete_action(self):
        """Test that mixin has soft_delete_selected action."""
        assert hasattr(SoftDeleteAdminMixin, 'soft_delete_selected')
    
    def test_mixin_has_restore_action(self):
        """Test that mixin has restore_selected action."""
        assert hasattr(SoftDeleteAdminMixin, 'restore_selected')
    
    def test_mixin_has_get_actions_method(self):
        """Test that mixin has get_actions method."""
        assert hasattr(SoftDeleteAdminMixin, 'get_actions')
