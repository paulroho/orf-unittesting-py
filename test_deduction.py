import pytest
from deduction import apply_deduction


@pytest.mark.parametrize("amount,expected", [
    (999, 999),
    (1000, 1000),
    (1100, 990),
])
def test_apply_deduction(amount, expected):
    assert apply_deduction(amount) == expected