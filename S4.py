import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------
# 1. Load Data Files
# ------------------------------------------
file_orig = "S2_11v.csv"   # Baseline PTM model
file_uaub = "S4_uaub0.csv"  # UA = UB = 0 (No vertical field mobility degradation)
file_vsat = "S4_vsat100.csv"  # VSAT x 100 (High velocity saturation threshold)

df_orig = pd.read_csv(file_orig, sep=r"\s*,\s*", engine="python")
df_uaub = pd.read_csv(file_uaub, sep=r"\s*,\s*", engine="python")
df_vsat = pd.read_csv(file_vsat, sep=r"\s*,\s*", engine="python")

# Extract VGS and ID (converted to uA)
vgs_orig = df_orig["Vg"].to_numpy()
id_orig_uA = np.abs(df_orig["Id(M1)"].to_numpy()) * 1e6

vgs_uaub = df_uaub["Vg"].to_numpy()
id_uaub_uA = np.abs(df_uaub["Id(M1)"].to_numpy()) * 1e6

vgs_vsat = df_vsat["Vg"].to_numpy()
id_vsat_uA = np.abs(df_vsat["Id(M1)"].to_numpy()) * 1e6

# ------------------------------------------
# 2. Extract On-State Current (at VGS = 1.1 V)
# ------------------------------------------
id_1p1_orig = id_orig_uA[-1]
id_1p1_uaub = id_uaub_uA[-1]
id_1p1_vsat = id_vsat_uA[-1]

print("--- Exercise S4 Current Extraction (VGS = 1.1 V, VDS = 1.1 V) ---")
print(f"Original PTM model : {id_1p1_orig:.2f} uA  ({id_1p1_orig / 1e3:.4f} mA)")
print(f"UA = UB = 0        : {id_1p1_uaub:.2f} uA  ({id_1p1_uaub / 1e3:.4f} mA)")
print(f"VSAT x 100         : {id_1p1_vsat:.2f} uA  ({id_1p1_vsat / 1e3:.4f} mA)")

# ------------------------------------------
# 3. Plotting Comparative Transfer Curves
# ------------------------------------------
plt.figure(figsize=(8, 5))

plt.plot(vgs_orig, id_orig_uA, label="Original PTM model", linewidth=2)
plt.plot(vgs_uaub, id_uaub_uA, label="UA = UB = 0", linewidth=1.8)
plt.plot(vgs_vsat, id_vsat_uA, label="VSAT x 100", linewidth=1.8)

plt.xlabel(r"Gate voltage $V_{GS}$ (V)")
plt.ylabel(r"Drain current $I_D$ ($\mu$A)")
plt.title("S4: Effect of Mobility Degradation and Velocity Saturation")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("S4_mobility_vsat.png", dpi=300)
plt.show()