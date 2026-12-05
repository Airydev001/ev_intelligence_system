def calculate_soh(current_capacity, reference_capacity):
    return (current_capacity / reference_capacity) * 100


def test_calculate_soh():
    result = calculate_soh(1.85, 2.0)

    assert result == 92.5