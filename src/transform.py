def transform_record(row):

    try:
        battery_id = row["battery_id"].strip()

        voltage = float(row["voltage"])
        temperature = float(row["temperature"])
        capacity = float(row["capacity"])

        if not battery_id:
            raise ValueError("Missing battery ID")

        if voltage <= 0:
            raise ValueError("Invalid voltage")

        if capacity <= 0:
            raise ValueError("Invalid capacity")

        if temperature < -40 or temperature > 100:
            raise ValueError("Suspicious temperature")

        return {
            "battery_id": battery_id,
            "voltage": voltage,
            "temperature": temperature,
            "capacity": capacity
        }, None

    except (ValueError, TypeError, KeyError) as error:
        return None, str(error)
