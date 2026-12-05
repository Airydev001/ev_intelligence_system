from src.validation import validate_measurement


def test_valid_measurement():

    record = {
        "battery_id": "B0005",
        "voltage": 4.1,
        "capacity": 1.85
    }

    assert validate_measurement(record) is True