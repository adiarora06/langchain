"""Test `structured_query` module."""

from collections.abc import Sequence

import pytest

from langchain_core.structured_query import Comparator, Operator, Visitor


class FakeVisitor(Visitor):
    """Minimal `Visitor` implementation for exercising `_validate_func`."""

    allowed_comparators: Sequence[Comparator] | None = [Comparator.EQ]
    allowed_operators: Sequence[Operator] | None = [Operator.AND]

    def visit_operation(self, operation: object) -> object:
        return operation

    def visit_comparison(self, comparison: object) -> object:
        return comparison

    def visit_structured_query(self, structured_query: object) -> object:
        return structured_query


def test_validate_func_disallowed_operator_error_message() -> None:
    """A disallowed operator should raise with the correct "operators" wording."""
    visitor = FakeVisitor()
    with pytest.raises(ValueError, match="Allowed operators are") as exc_info:
        visitor._validate_func(Operator.OR)
    assert "Allowed comparators are" not in str(exc_info.value)


def test_validate_func_disallowed_comparator_error_message() -> None:
    """A disallowed comparator should raise with the correct "comparators" wording."""
    visitor = FakeVisitor()
    with pytest.raises(ValueError, match="Allowed comparators are") as exc_info:
        visitor._validate_func(Comparator.NE)
    assert "Allowed operators are" not in str(exc_info.value)
