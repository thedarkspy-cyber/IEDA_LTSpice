import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. Load Datasets
# ==========================================
# TCAD Files (Comma-delimited)
df_tcad_vg = pd.read_csv('IdVg_0.4_tcad.csv', sep=r'\s*,\s*', engine='python')
df_tcad_vd = pd.read_csv('IdVd_0.9_tcad.csv', sep=r'\s*,\s*', engine='python')

# SPICE Files (Handles tab, space, or comma delimiters)
df_spice_vg = pd.read_csv('S6_VDS_0.4.csv', sep=r'\s+|,|\t', engine='python')
df_spice_vd = pd.read_csv('S6_VGS_0.9.csv', sep=r'\s+|,|\t', engine='python')

# Standardize TCAD column names
df_tcad_vg.columns = ['Vg', 'Id']
df_tcad_vd.columns = ['Vd', 'Id']

# ==========================================
# 2. Filter to Standard 0–1.1 V Supply Range
# ==========================================
tcad_vg_sub = df_tcad_vg[df_tcad_vg['Vg'] <= 1.1]
tcad_vd_sub = df_tcad_vd[df_tcad_vd['Vd'] <= 1.1]

# ==========================================
# 3. Create Side-by-Side Comparison Plots
# ==========================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# --- Plot 1: Transfer Characteristic (Id - Vg at Vds = 0.4 V) ---
ax1.plot(tcad_vg_sub['Vg'], np.abs(tcad_vg_sub['Id']) * 1e3, 
         'o-', label='TCAD Simulation', color='tab:blue', markersize=4, linewidth=1.5)
ax1.plot(df_spice_vg['Vg'], np.abs(df_spice_vg['Id(M1)']) * 1e3, 
         '--', label='SPICE Calibrated (S6)', color='tab:orange', linewidth=2)

ax1.set_xlabel('Gate Voltage $V_G$ (V)', fontsize=11)
ax1.set_ylabel('Drain Current $I_D$ (mA)', fontsize=11)
ax1.set_title('S6: Transfer Characteristic ($V_{DS} = 0.4$ V)', fontsize=12, fontweight='bold')
ax1.set_xlim(0, 1.1)
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize=10)

# --- Plot 2: Output Characteristic (Id - Vd at Vgs = 0.9 V) ---
ax2.plot(tcad_vd_sub['Vd'], np.abs(tcad_vd_sub['Id']) * 1e3, 
         'o-', label='TCAD Simulation', color='tab:blue', markersize=4, linewidth=1.5)
ax2.plot(df_spice_vd['Vd'], np.abs(df_spice_vd['Id(M1)']) * 1e3, 
         '--', label='SPICE Calibrated (S6)', color='tab:orange', linewidth=2)

ax2.set_xlabel('Drain Voltage $V_D$ (V)', fontsize=11)
ax2.set_ylabel('Drain Current $I_D$ (mA)', fontsize=11)
ax2.set_title('S6: Output Characteristic ($V_{GS} = 0.9$ V)', fontsize=12, fontweight='bold')
ax2.set_xlim(0, 1.1)
ax2.grid(True, alpha=0.3)
ax2.legend(fontsize=10)

plt.tight_layout()
plt.savefig('S6_Overlay.png', dpi=300)
plt.show()