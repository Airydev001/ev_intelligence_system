def validate_battery_record(record):

    errors = []

    if not record.get("battery_id"):
        errors.append("Missing battery ID")

    if record.get("voltage") is None:
        errors.append("Missing voltage")
    elif record["voltage"] <= 0:
        errors.append("Invalid voltage")

    if record.get("capacity") is None:
        errors.append("Missing capacity")
    elif record["capacity"] < 0:
        errors.append("Invalid capacity")

    return errors