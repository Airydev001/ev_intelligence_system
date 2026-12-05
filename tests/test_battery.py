# def calculate_soh(current_capacity, reference_capacity):
#     return (current_capacity / reference_capacity) * 100


# def test_calculate_soh():
#     result = calculate_soh(1.85, 2.0)

#     assert result == 92.5
import pytest

from src.battery import calculate_soh


def test_calculate_soh():
    result = calculate_soh(1.85, 2.0)

    assert result == 92.5


def test_zero_current_capacity():
    result = calculate_soh(0, 2.0)

    assert result == 0


def test_negative_current_capacity():
    with pytest.raises(ValueError):
        calculate_soh(-1.0, 2.0)


def test_zero_reference_capacity():
    with pytest.raises(ValueError):
        calculate_soh(1.85, 0)