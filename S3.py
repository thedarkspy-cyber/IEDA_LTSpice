import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------
# 1. Load S3 CSV File
# ------------------------------------------
file_s3 = "S3.csv"
data_s3 = pd.read_csv(file_s3, sep=r"\s*,\s*", engine="python")

print("Loaded columns:", data_s3.columns.tolist())

# ------------------------------------------
# 2. Plot Output Characteristics (ID vs VDS)
# ------------------------------------------
plt.figure(figsize=(8, 5))

# Extract unique gate voltage steps (300m, 600m, 900m, 1.5)
vgs_values = data_s3["Parameter_Value"].unique()

for val in vgs_values:
    sub = data_s3[data_s3["Parameter_Value"] == val]
    vds = sub["Vd"].to_numpy()
    id_mA = np.abs(sub["Id(M1)"].to_numpy()) * 1e3  # Convert A to mA
    
    # Clean label formatting
    if str(val).endswith('m'):
        vgs_volts = float(str(val)[:-1]) / 1000.0
    else:
        vgs_volts = float(val)
        
    plt.plot(vds, id_mA, label=f"VGS = {vgs_volts:.1f} V")

plt.xlabel(r"Drain voltage $V_{DS}$ (V)")
plt.ylabel(r"Drain current $I_D$ (mA)")
plt.title("S3: Output Characteristics")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("S3_output_characteristics.png", dpi=300)
plt.show()

# ------------------------------------------
# 3. Parameter Extraction (gds and ro)
# ------------------------------------------
# Extraction at VGS = 1.5 V in saturation (around VDS = 1.0 V)
sub_1p5 = data_s3[data_s3["Parameter_Value"] == "1.5"]
vds_1p5 = sub_1p5["Vd"].to_numpy()
id_1p5 = np.abs(sub_1p5["Id(M1)"].to_numpy())

# Calculate output conductance gds = d(ID) / d(VDS)
gds_array = np.gradient(id_1p5, vds_1p5)

# Find index nearest to VDS = 1.0 V
idx_1V = np.argmin(np.abs(vds_1p5 - 1.0))
gds_val = gds_array[idx_1V]
ro_val = 1.0 / gds_val

print("\n--- S3 Extracted Parameters ---")
print(f"gds (Output Conductance) : {gds_val:.6e} S")
print(f"ro  (Output Resistance)  : {ro_val / 1e3:.4f} kOhm ({ro_val:.2f} Ohm)")