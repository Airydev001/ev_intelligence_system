def calculate_soh(current_capacity, reference_capacity):
    if reference_capacity <= 0:
        raise ValueError("Reference capacity must be positive")

    return (current_capacity / reference_capacity) * 100


current_capacity = 1.85
reference_capacity = 2.0

soh = calculate_soh(current_capacity, reference_capacity)

print(f"Battery SOH: {soh:.2f}%")