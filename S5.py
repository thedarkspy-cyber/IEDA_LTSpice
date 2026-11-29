import numpy as np
import matplotlib.pyplot as plt

def parse_ltspice_export(filepath):
    """Parses exported text files from LTspice stepped simulations."""
    steps = {}
    current_step = None
    x_data, y_data = [], []
    
    with open(filepath, 'r') as f:
        for line in f:
            line_str = line.strip()
            if not line_str:
                continue
            if line_str.startswith('Step Information:'):
                if current_step is not None:
                    steps[current_step] = (np.array(x_data), np.array(y_data))
                current_step = line_str.split('Step Information:')[1].strip()
                x_data, y_data = [], []
            elif line_str.startswith(('Vg', 'Vd', 'VGS', 'VDS')):
                continue
            else:
                parts = line_str.split()
                if len(parts) >= 2:
                    try:
                        x_data.append(float(parts[0]))
                        y_data.append(float(parts[1]))
                    except ValueError:
                        pass
        if current_step is not None:
            steps[current_step] = (np.array(x_data), np.array(y_data))
            
    return steps

# Load data files
data_transfer = parse_ltspice_export('S5_0.4_U0.txt')
data_output = parse_ltspice_export('S5_1.1_U0.txt')

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# 1. Linear Transfer Characteristics (Id - Vg at Vds = 0.4V)
for step_label, (vg, id_val) in data_transfer.items():
    # Replaces 'Vth0' in the step text with the parameter we are checking, as I have reused the code, just changing the name
    vth_val = step_label.split()[0].replace('Vth0', 'U0')
    axes[0].plot(vg, id_val * 1e3, label=vth_val, linewidth=2)
axes[0].set_xlabel('Gate Voltage $V_{GS}$ (V)', fontsize=12)
axes[0].set_ylabel('Drain Current $I_D$ (mA)', fontsize=12)
axes[0].set_title('$I_D - V_{GS}$ Transfer Curve ($V_{DS}=0.4$ V)', fontsize=13)
axes[0].grid(True, linestyle='--', alpha=0.7)
axes[0].legend(fontsize=11)

# 2. Linear Output Characteristics (Id - Vd at Vgs = 1.1V)
for step_label, (vd, id_val) in data_output.items():
    # Replaces 'Vth0' in the step text with the parameter we are checking, as I have reused the code, just changing the name
    vth_val = step_label.split()[0].replace('Vth0', 'U0')
    axes[1].plot(vd, id_val * 1e3, label=vth_val, linewidth=2)
axes[1].set_xlabel('Drain Voltage $V_{DS}$ (V)', fontsize=12)
axes[1].set_ylabel('Drain Current $I_D$ (mA)', fontsize=12)
axes[1].set_title('$I_D - V_{DS}$ Output Curve ($V_{GS}=1.1$ V)', fontsize=13)
axes[1].grid(True, linestyle='--', alpha=0.7)
axes[1].legend(fontsize=11)

plt.tight_layout()
plt.savefig('U0_plots.png', dpi=300)
plt.show()