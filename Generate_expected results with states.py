# this script calculates the expected results for a 16x16 Reconfigurable Intelligent Surface (RIS) array
# based on user-defined incident and target reflection angles.
# It computes the binary cell states, phase, and amplitude for each element in the array,
# then simulates the scattered field pattern and saves the state file where the user chooses.

import os
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, messagebox

print('Initializing physical constants...')
freq = 5.8e9            # Frequency (Hz)
c = 3e8                 # Speed of light (m/s)
lam = c / freq          # Wavelength (m)
beta = 2 * np.pi / lam  # Phase constant (rad/m)
eta0 = 377.0            # Intrinsic impedance of free space (Ohm)

# 16x16 Array configuration matching the paper
M = 16
N = 16
dx = 25.85e-3           # Element spacing along X (m)
dy = 25.85e-3           # Element spacing along Y (m)

# Calibrated effective values updated from HFSS readings
sigma_eff_on  = 0.0015486
phase_eff_on  = np.deg2rad(-143.94)
sigma_eff_off = 0.0016917
phase_eff_off = np.deg2rad(52.61)

# Element spatial coordinates centered at zero
x_coords = (np.arange(M) - (M - 1) / 2.0) * dx
y_coords = (np.arange(N) - (N - 1) / 2.0) * dy
X, Y = np.meshgrid(x_coords, y_coords)

# Angular distance calculation function
def angular_distance(p1, p2):
    diff = np.abs(p1 - p2)
    return np.minimum(diff, 2 * np.pi - diff)


def calculate_states(theta_inc_deg, theta_sc_deg):
    theta_inc = np.deg2rad(theta_inc_deg)
    theta_sc = np.deg2rad(theta_sc_deg)

    phase_req = -(beta * X * (np.sin(theta_inc) + np.sin(theta_sc)))
    phase_req = np.mod(phase_req, 2 * np.pi)

    p_on_mod = np.mod(phase_eff_on, 2 * np.pi)
    p_off_mod = np.mod(phase_eff_off, 2 * np.pi)

    dist_on = angular_distance(phase_req, p_on_mod)
    dist_off = angular_distance(phase_req, p_off_mod)

    condition = dist_on < dist_off

    cell_states = np.where(condition, 1, 0)
    cell_phase = np.where(condition, phase_eff_on, phase_eff_off)
    cell_amp = np.where(condition, np.sqrt(sigma_eff_on), np.sqrt(sigma_eff_off))

    return cell_states, cell_amp, cell_phase, theta_inc, theta_sc


def calculate_scattered_field(cell_amp, cell_phase, theta_inc):
    theta_obs = np.linspace(-np.pi / 2, np.pi / 2, 360)
    Esc_RIS = np.zeros_like(theta_obs, dtype=complex)

    for idx, theta in enumerate(theta_obs):
        phase_r = beta * (X * np.sin(theta))
        field_matrix = (
            cell_amp
            * np.exp(1j * cell_phase)
            * np.exp(1j * beta * (X * np.sin(theta_inc)))
            * np.exp(1j * phase_r)
        )
        Esc_RIS[idx] = np.sum(field_matrix)

    Esc_dB = 20 * np.log10(np.abs(Esc_RIS))
    Esc_dB_norm = Esc_dB - np.max(Esc_dB)
    theta_obs_deg = np.rad2deg(theta_obs)

    return theta_obs_deg, Esc_dB_norm


def save_state_matrix(cell_states, path):
    np.savetxt(path, cell_states, fmt='%d', delimiter=' ')


def plot_scattering(theta_obs_deg, Esc_dB_norm, theta_sc_deg, save_dir):
    plt.figure(figsize=(8, 6))
    plt.plot(theta_obs_deg, Esc_dB_norm, 'b', linewidth=2, label='Proposed Method (Effective CRCS)')
    plt.axvline(
        x=theta_sc_deg,
        color='r',
        linestyle='--',
        linewidth=1.5,
        label=f'Target Steering Angle ({theta_sc_deg:g} deg)',
    )
    plt.xlabel('Observation Angle (deg)')
    plt.ylabel('Normalized Scattered Field (dB)')
    plt.title('RIS Radiation / Scattering Pattern')
    plt.grid(True)
    plt.legend(loc='best')

    plot_path = os.path.join(save_dir, 'RIS_Scattering_Pattern.png')
    plt.savefig(plot_path, dpi=300)
    plt.show()
    plt.close()
    return plot_path


def on_generate():
    try:
        theta_inc_deg = float(entry_incident.get())
        theta_sc_deg = float(entry_target.get())
    except ValueError:
        messagebox.showerror('Invalid input', 'Please enter numeric values for angles.')
        return

    if not (-90 <= theta_inc_deg <= 90) or not (-90 <= theta_sc_deg <= 90):
        messagebox.showerror('Out of range', 'Angles must be between -90 and 90 degrees.')
        return

    cell_states, cell_amp, cell_phase, theta_inc, theta_sc = calculate_states(
        theta_inc_deg, theta_sc_deg
    )

    save_path = filedialog.asksaveasfilename(
        title='Save state file',
        defaultextension='.txt',
        filetypes=[('Text files', '*.txt'), ('All files', '*.*')],
        initialfile='states.txt',
    )

    if not save_path:
        return

    try:
        save_state_matrix(cell_states, save_path)
    except Exception as exc:
        messagebox.showerror('Save failed', f'Could not save state file:\n{exc}')
        return

    save_dir = os.path.dirname(save_path) or os.getcwd()
    theta_obs_deg, Esc_dB_norm = calculate_scattered_field(cell_amp, cell_phase, theta_inc)
    plot_path = plot_scattering(theta_obs_deg, Esc_dB_norm, theta_sc_deg, save_dir)

    messagebox.showinfo(
        'Done',
        f'State file saved to:\n{save_path}\n\nPlot saved to:\n{plot_path}',
    )


root = tk.Tk()
root.title('RIS Expected State Generator')
root.resizable(False, False)
root.configure(padx=16, pady=12)

frame = tk.Frame(root)
frame.pack(fill='both', expand=True)

label_incident = tk.Label(frame, text='Incident Angle (deg):')
label_incident.grid(row=0, column=0, sticky='w', pady=(0, 8))
entry_incident = tk.Entry(frame, width=20)
entry_incident.grid(row=0, column=1, pady=(0, 8))
entry_incident.insert(0, '0')

label_target = tk.Label(frame, text='Target Reflection Angle (deg):')
label_target.grid(row=1, column=0, sticky='w', pady=(0, 8))
entry_target = tk.Entry(frame, width=20)
entry_target.grid(row=1, column=1, pady=(0, 8))
entry_target.insert(0, '10')

button_generate = tk.Button(frame, text='Generate and Save States', width=24, command=on_generate)
button_generate.grid(row=2, column=0, columnspan=2, pady=(12, 0))

label_note = tk.Label(
    frame,
    text='Enter the two angles and save the state matrix anywhere.\nThe plot will be saved alongside the state file.',
    justify='left',
    fg='gray20',
    wraplength=320,
)
label_note.grid(row=3, column=0, columnspan=2, pady=(12, 0))

root.mainloop()
