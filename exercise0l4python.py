import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Read LTspice exported data
df = pd.read_csv("Inverter.csv", sep='\t')

# 2. Display column names
print("Column names:", df.columns.tolist())

# 3. Extract input and output voltages
# Change these names if your CSV uses different column names
vin = df["Vin"]
vout = df["V(vout)"]

# 4. Supply voltage
VDD = 5.0

# 5. Calculate switching threshold Vm
# Vm is the input voltage when Vout = VDD/2
half_vdd = VDD / 2

# Sort data according to input voltage
sorted_indices = np.argsort(vin)
vin_sorted = np.array(vin)[sorted_indices]
vout_sorted = np.array(vout)[sorted_indices]

# Interpolate to find Vm
Vm = np.interp(half_vdd, vout_sorted[::-1], vin_sorted[::-1])

print(f"Switching threshold Vm = {Vm:.4f} V")

# 6. Plot Voltage Transfer Characteristic
plt.figure(figsize=(8, 5))

plt.plot(vin, vout, linewidth=2, label="VTC")

# Mark switching threshold
plt.axvline(Vm, linestyle='--',
            label=f"Vm = {Vm:.3f} V")

plt.axhline(half_vdd, linestyle=':',
            label=f"VDD/2 = {half_vdd:.2f} V")

plt.scatter(Vm, half_vdd, zorder=5)

# 7. Labels and formatting
plt.xlabel("Input Voltage VIN (V)")
plt.ylabel("Output Voltage VOUT (V)")
plt.title("Voltage Transfer Characteristic of CMOS Inverter")

plt.grid(True)
plt.legend()
plt.tight_layout()

# 8. Save image at 300 DPI
plt.savefig("VTC_Plot.png", dpi=300)

# 9. Display plot
plt.show()

print("Plot saved successfully as VTC_Plot.png")