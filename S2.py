
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Change these filenames to your actual exports
file_50mV = "S2_50mv.csv"
file_1p1V = "S2_11v.csv"

# Read LTspice exported text files
data_50mV = pd.read_csv(file_50mV, sep=r",")
data_1p1V = pd.read_csv(file_1p1V, sep=r",")

# Print column names so you can check them
print("50 mV columns:", data_50mV.columns.tolist())
print("1.1 V columns:", data_1p1V.columns.tolist())

# Expected columns: Vg and Id(M1)
VGS_50 = data_50mV["Vg"].to_numpy()
ID_50 = np.abs(data_50mV["Id(M1)"].to_numpy())

VGS_11 = data_1p1V["Vg"].to_numpy()
ID_11 = np.abs(data_1p1V["Id(M1)"].to_numpy())

# Convert current to microamps for linear plots
ID_50_uA = ID_50 * 1e6
ID_11_uA = ID_11 * 1e6

# ------------------------------------------
# 1. Linear-scale transfer plot
# ------------------------------------------
plt.figure(figsize=(8, 5))

plt.plot(VGS_50, ID_50_uA, label=r"$V_{DS} = 50\text{ mV}$")
plt.plot(VGS_11, ID_11_uA, label=r"$V_{DS} = 1.1\text{ V}$")

plt.xlabel(r"Gate-source voltage $V_{GS}$ (V)")
plt.ylabel(r"Drain current $I_D$ ($\mu$A)")
plt.title("S2 (Linear Scale)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("S2_linear.png", dpi=300)
plt.show()

# ------------------------------------------
# 2. Logarithmic-scale transfer plot
# ------------------------------------------
plt.figure(figsize=(8, 5))

plt.semilogy(VGS_50, np.maximum(ID_50, 1e-15), label=r"$V_{DS} = 50\text{ mV}$")
plt.semilogy(VGS_11, np.maximum(ID_11, 1e-15), label=r"$V_{DS} = 1.1\text{ V}$")

plt.xlabel(r"Gate-source voltage $V_{GS}$ (V)")
plt.ylabel(r"Drain current $I_D$ (A, logarithmic)")
plt.title("S2 (Log Scale)")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("S2_logarithmic.png", dpi=300)
plt.show()

# ------------------------------------------
# 3. Extract ION and IOFF
# ------------------------------------------
# ION: ID at VGS = 1.1 V
# IOFF: ID at VGS = 0 V

ION_50 = np.interp(1.1, VGS_50, ID_50)
ION_11 = np.interp(1.1, VGS_11, ID_11)

IOFF_50 = np.interp(0.0, VGS_50, ID_50)
IOFF_11 = np.interp(0.0, VGS_11, ID_11)

print("\n--- Current extraction ---")
print(f"ION at VDS = 50 mV: {ION_50:.6e} A")
print(f"ION at VDS = 1.1 V: {ION_11:.6e} A")
print(f"IOFF at VDS = 50 mV: {IOFF_50:.6e} A")
print(f"IOFF at VDS = 1.1 V: {IOFF_11:.6e} A")

# ------------------------------------------
# 4. Estimate subthreshold slope (SS)
# ------------------------------------------
# SS = dVGS / d(log10(ID)), reported in mV/decade.
# This is a numerical estimate over the subthreshold region.
def estimate_ss(vgs, current):
    mask = (current > 0) & (current < 1e-6)
    v = vgs[mask]
    i = current[mask]

    if len(i) < 3:
        return np.nan

    order = np.argsort(v)
    v = v[order]
    log_i = np.log10(i[order])

    slopes = np.gradient(v, log_i)
    valid = np.isfinite(slopes) & (slopes > 0)

    if not np.any(valid):
        return np.nan

    return np.min(slopes[valid]) * 1000

SS_50 = estimate_ss(VGS_50, ID_50)
SS_11 = estimate_ss(VGS_11, ID_11)

print(f"Estimated SS at VDS = 50 mV: {SS_50:.2f} mV/dec")
print(f"Estimated SS at VDS = 1.1 V: {SS_11:.2f} mV/dec")

# ------------------------------------------
# 5. Extract Threshold Voltage (VTH)
# ------------------------------------------
# Method 1: Maximum gm extrapolation at VDS = 50 mV
gm_50 = np.gradient(ID_50, VGS_50)
idx_max = np.argmax(gm_50)
vgs_max_gm = VGS_50[idx_max]
id_max_gm = ID_50[idx_max]
max_gm = gm_50[idx_max]

VTH_lin = vgs_max_gm - (id_max_gm / max_gm) - (0.05 / 2)

# Method 2: Constant current method (Icc = 100 nA * W / L)
I_cc = 100e-9 * (1e-6 / 65e-9)  # ~1.54 uA
VTH_cc_50 = np.interp(I_cc, ID_50, VGS_50)
VTH_cc_11 = np.interp(I_cc, ID_11, VGS_50)

print("\n--- Threshold Voltage Extraction ---")
print(f"I_cc threshold criterion: {I_cc * 1e6:.2f} uA")
print(f"VTH,lin (Linear extrapolation at VDS = 50 mV): {VTH_lin:.3f} V")
print(f"VTH,cc  (Constant current at VDS = 50 mV):     {VTH_cc_50:.3f} V")
print(f"VTH,cc  (Constant current at VDS = 1.1 V):      {VTH_cc_11:.3f} V")