import numpy as np
#size of the data
NUM_READINGS = 1_000_000
np.random.seed(42)
mean_temp = 45.0
std_dev_temp = 12.0
temperature_data = np.random.normal(loc=mean_temp, scale=std_dev_temp, size=NUM_READINGS)
# print(f"Data array size: {temperature_data.size} elements")
# print(f"First 5 temperatures: {temperature_data[:5]}")

def calculate_mean_loop(data):
    total = 0
    count = 0
    for value in data:
        total += value
        count += 1
        return total / count

    loop_mean = calculate_mean_loop(temperature_data)
    print(f"Mean (Loop method): {loop_mean:.4f}")

def calculate_mean_numpy(data):
    return np.mean(data)

numpy_mean = calculate_mean_numpy(temperature_data)
print(f"Mean (NumPy method): {numpy_mean:.4f}")

# Time the NumPy vectorized function (will be fast)
# Time the NumPy vectorized function (will be fast)
print(“ — — Timing the NumPy Vectorization — -”)
%timeit -n 10 -r 5 calculate_mean_numpy(temperature_data)