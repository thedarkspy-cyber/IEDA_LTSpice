import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
df_vg = pd.read_csv('S5_idvg_rdsw.csv')
df_vd = pd.read_csv('S5_idvd_rdsw.csv')

# Create a 1x2 subplot structure
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# 1. Transfer Characteristics (Id vs Vg at Vds = 0.4V)
for val, group in df_vg.groupby('Parameter_Value', sort=False):
    axes[0].plot(group['Vg'], group['Id(M1)'] * 1e6, label=f'RDSW = {val}', linewidth=2)

axes[0].set_xlabel('Gate Voltage $V_{GS}$ (V)', fontsize=12)
axes[0].set_ylabel('Drain Current $I_D$ ($\mu$A)', fontsize=12)
axes[0].set_title('$I_D - V_{GS}$ at $V_{DS} = 0.4$ V', fontsize=13)
axes[0].grid(True, linestyle='--', alpha=0.7)
axes[0].legend(fontsize=11)

# 2. Output Characteristics (Id vs Vd at Vgs = 1.1V)
for val, group in df_vd.groupby('Parameter_Value', sort=False):
    axes[1].plot(group['Vd'], group['Id(M1)'] * 1e6, label=f'RDSW = {val}', linewidth=2)

axes[1].set_xlabel('Drain Voltage $V_{DS}$ (V)', fontsize=12)
axes[1].set_ylabel('Drain Current $I_D$ ($\mu$A)', fontsize=12)
axes[1].set_title('$I_D - V_{DS}$ at $V_{GS} = 1.1$ V', fontsize=13)
axes[1].grid(True, linestyle='--', alpha=0.7)
axes[1].legend(fontsize=11)

plt.suptitle('S5: Effect of VSAT', fontsize=14, y=1.02)
plt.tight_layout()

# Save and display figure
plt.savefig('rdsw_plots.png', dpi=300, bbox_inches='tight')
plt.show()