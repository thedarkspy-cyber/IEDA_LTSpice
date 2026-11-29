import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Set working directory to current script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 1. Load exported S7.txt file
df_vtc = pd.read_csv('S7.txt', sep=r'\s+|,|\t', engine='python')
df_vtc.columns = ['Vin', 'Vout']

vin = df_vtc['Vin'].to_numpy()
vout = df_vtc['Vout'].to_numpy()

# 2. Extract Switching Threshold V_M (where Vout = Vin)
diff = np.abs(vout - vin)
idx_vm = np.argmin(diff)
vm_val = vin[idx_vm]

print(f"Extracted Switching Threshold V_M = {vm_val:.4f} V")

# 3. Plot Voltage Transfer Curve (VTC)
plt.figure(figsize=(7, 5))
plt.plot(vin, vout, color='tab:blue', linewidth=2, label=r'$V_{OUT}$ vs $V_{IN}$')
#plt.plot(vin, vin, '--', color='gray', alpha=0.7, label=r'$V_{OUT} = V_{IN}$')
#plt.axvline(vm_val, color='tab:red', linestyle=':', label=f'$V_M = {vm_val:.3f}$ V')
#plt.axhline(vm_val, color='tab:red', linestyle=':')

plt.xlabel(r'Input Voltage $V_{IN}$ (V)', fontsize=11)
plt.ylabel(r'Output Voltage $V_{OUT}$ (V)', fontsize=11)
plt.title('S7: CMOS Inverter Curve', fontsize=12, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.legend(fontsize=10)
plt.tight_layout()

plt.savefig('S7_Plot.png', dpi=300)
plt.show()