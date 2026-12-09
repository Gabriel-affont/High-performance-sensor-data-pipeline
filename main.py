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

#pressure section
np.random.seed(43)
pressure_data = np.random.uniform(low=100.0 , high=500.0, size=1_000_000)
print("Data arrays ready.")
print("\n --Temperature statistics--")
temp_mean = np.mean(temperature_data)
temp_median = np.median(temperature_data)
temp_std_dev = np.std(temperature_data)
#percintiles
temp_p5 = np.percentile(temperature_data, 5)#5th percentle
temp_p95 = np.percentile(temperature_data, 95)#95th percentile

print(f"Mean (Average): {temp_mean:.2f}°C")
print(f"Median (Middle): {temp_median:.2f}°C")
print(f"Standard Deviation: {temp_std_dev:.2f}°C")
print(f"90% Normal Range: {temp_p5:.2f}°C to {temp_p95:.2f}°C")

#pressure section
print("\n — — Pressure Statistics — -")
# Calculate all 5 measures for Pressure
pressure_stats = {
"Mean": np.mean(pressure_data),
"Median": np.median(pressure_data),
"Std. Dev": np.std(pressure_data),
"5th %tile": np.percentile(pressure_data, 5),
"95th %tile": np.percentile(pressure_data, 95),
}
for label, value in pressure_stats.items():
    print(f"{label:<12}: {value:.2f} kPa")

#Creating sensors
np.random.seed(42)
status_code = np.random.choice(
    a=[0, 1, 2, 3],
    size=len(temperature_data),
    p=[0.85, 0.10, 0.03, 0.02] #0=Normal, 1=Warning, 2=Critical, 3=Offline
)
print(status_code[:5])

temp_mean = np.mean(temperature_data)
temp_std = np.std(temperature_data)
SEVERITY_THRESHOLD = temp_mean + (3 * temp_std)
print(f"Severe outlier threshold: {SEVERITY_THRESHOLD:.2f}°C")
#Mask 1 Reading where system status = critical
critical_status_mask = (status_code == 2)
#Mask 2 Reading where temperature exceeds the threshold
high_temp_outlier_mask = (temperature_data > SEVERITY_THRESHOLD)
print(f"Number of critical status readings: {np.sum(critical_status_mask)}")
print(f"Number of high temperature outliers: {np.sum(high_temp_outlier_mask)}")
critical_anomaly_mask = critical_status_mask & high_temp_outlier_mask
extracted_anomalies = temperature_data[critical_anomaly_mask]
anomaly_count = critical_anomaly_mask.sum()
print("\n - - Final results")
print(f"Number of critical anomalies detected: {anomaly_count}")
print(f"Sample Temperatures: {extracted_anomalies[:5]}")
#data cleaning 
valid_data_mask = (status_code != 3 )
valid_median_temp = np.median(temperature_data[valid_data_mask])
print(f"median of all valid readings: {valid_median_temp:.2f}°C")
#implementing the conditional replacement 
cleaned_temperature_data = np.where(status_code == 3,
valid_median_temp,
temperature_data)

imputed_count = (status_code == 3).sum()
print(f"total number of imputed readings: {imputed_count}")