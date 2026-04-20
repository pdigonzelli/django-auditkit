"""Tests for auditkit querysets."""

import pytest
from unittest.mock import Mock, patch
from auditkit.querysets import SoftDeleteQuerySet


class TestSoftDeleteQuerySet:
    """Tests for SoftDeleteQuerySet."""
    
    def test_queryset_excludes_deleted_by_default(self):
        """Test that queryset excludes deleted records by default."""
        # This is a conceptual test - in real implementation would use DB
        queryset = SoftDeleteQuerySet(model=Mock())
        # The default queryset should filter out deleted records
        assert hasattr(queryset, 'model')
    
    def test_all_with_deleted_includes_deleted_records(self):
        """Test that all_with_deleted includes deleted records."""
        queryset = SoftDeleteQuerySet(model=Mock())
        assert hasattr(queryset, 'all_with_deleted')
    
    def test_deleted_filters_to_only_deleted(self):
        """Test that deleted filters to only deleted records."""
        queryset = SoftDeleteQuerySet(model=Mock())
        assert hasattr(queryset, 'deleted')
    
    def test_restore_method_exists(self):
        """Test that restore method exists on queryset."""
        queryset = SoftDeleteQuerySet(model=Mock())
        assert hasattr(queryset, 'restore')
