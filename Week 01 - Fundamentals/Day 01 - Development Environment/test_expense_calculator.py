
import pytest

from src.expense_calculator import (
    calculate_total,
    calculate_average,
    find_highest_expense,
    calculate_category_total
)


@pytest.fixture
def sample_expenses():
    return [
        {"name": "Lunch", "category": "Food", "amount": 850},
        {"name": "Bus", "category": "Transport", "amount": 200},
        {"name": "Coffee", "category": "Food", "amount": 350},
        {"name": "Internet", "category": "Bills", "amount": 1500},
        {"name": "Shopping", "category": "Personal", "amount": 2000}
    ]


def test_calculate_total(sample_expenses):
    assert calculate_total(sample_expenses) == 4900


def test_calculate_average(sample_expenses):
    assert calculate_average(sample_expenses) == 980


def test_find_highest_expense(sample_expenses):
    result = find_highest_expense(sample_expenses)

    assert result["name"] == "Shopping"
    assert result["amount"] == 2000


def test_category_total(sample_expenses):
    result = calculate_category_total(sample_expenses)

    assert result["Food"] == 1200
    assert result["Transport"] == 200
    assert result["Bills"] == 1500


def test_empty_expenses():
    assert calculate_total([]) == 0
    assert calculate_average([]) == 0
    assert find_highest_expense([]) is None
    assert calculate_category_total([]) == {}


def test_single_expense():
    data = [
        {"name": "Lunch", "category": "Food", "amount": 500}
    ]

    assert calculate_total(data) == 500
    assert calculate_average(data) == 500
