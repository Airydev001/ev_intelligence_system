def calculate_soh(current_capacity, reference_capacity):

    if current_capacity < 0:
        raise ValueError("Current capacity cannot be negative")

    if reference_capacity <= 0:
        raise ValueError("Reference capacity must be positive")

    return (current_capacity / reference_capacity) * 100