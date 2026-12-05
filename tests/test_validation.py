from src.validate import validate_battery_record


def test_valid_battery_record():

    record = {
        "battery_id": "B0005",
        "voltage": 4.1,
        "capacity": 1.95
    }

    errors = validate_battery_record(record)

    assert errors == []


def test_missing_battery_id():

    record = {
        "battery_id": "",
        "voltage": 4.1,
        "capacity": 1.95
    }

    errors = validate_battery_record(record)

    assert "Missing battery ID" in errors


def test_negative_voltage():

    record = {
        "battery_id": "B0005",
        "voltage": -2.0,
        "capacity": 1.95
    }

    errors = validate_battery_record(record)

    assert "Invalid voltage" in errors


def test_negative_capacity():

    record = {
        "battery_id": "B0005",
        "voltage": 4.1,
        "capacity": -1.0
    }

    errors = validate_battery_record(record)

    assert "Invalid capacity" in errors