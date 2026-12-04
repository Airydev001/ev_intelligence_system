
import numpy as np
from scipy.io import loadmat

file_path = "data/raw/B0005.mat"

# Load MATLAB dataset
battery_data = loadmat(
    file_path,
    squeeze_me=True,
    struct_as_record=False
)

print("Available MATLAB variables:")
print(battery_data.keys())

# Access battery records
battery = battery_data["B0005"]

cycles = np.atleast_1d(battery.cycle)

print("\nTotal recorded operations:", len(cycles))

# Inspect the first operation
first_cycle = cycles[0]

print("\nOperation type:", first_cycle.type)
print("Ambient temperature:", first_cycle.ambient_temperature)

# Inspect available measurement fields
measurement = first_cycle.data

print("\nAvailable measurement fields:")
print(measurement._fieldnames)

# Inspect the measurement arrays
for field in measurement._fieldnames:
    value = getattr(measurement, field)

    if isinstance(value, np.ndarray):
        print(
            field,
            "| Shape:", value.shape,
            "| Data type:", value.dtype
        )
    else:
        print(field, "| Value:", value)
