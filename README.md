# 16x16 RIS Matrix and State Workflow for ANSYS HFSS

This repository contains a complete workflow for a 16x16 Reconfigurable Intelligent Surface (RIS) design.
It includes scripts to:
- generate the HFSS unit-cell matrix,
- compute the theoretical ON/OFF state map and expected scattering pattern,
- apply the generated state map to the HFSS model using diode boundary conditions.

## Files and Purpose

| File | Purpose |
|---|---|
| `Create matrix 16_16.py` | Automatic PyAEDT script that creates a 16x16 RIS matrix in HFSS and saves the project. |
| `old code for 16 by 16 matrix.py` | Manual HFSS scripting version for the same 16x16 matrix, run inside HFSS via Tools → Run Script. |
| `Generate_expected results with states.py` | GUI-enabled Python tool that computes the expected RIS state map and saves it to a `states.txt` file, then plots the predicted scattering pattern. |
| `array diode changer.py` | HFSS script that reads `states.txt` and updates diode lumped boundaries for the real simulation. |
| `requirements.txt` | Python dependencies required for the automatic matrix builder and the GUI state generator. |

---

## Full Workflow

This repository is designed to work as a three-step pipeline:

1. **Create the RF matrix model**
   - Use either `Create matrix 16_16.py` or `old code for 16 by 16 matrix.py`.
   - This generates the HFSS 16x16 RIS unit-cell array geometry and diode boundary objects.

2. **Generate the expected state file**
   - Run `Generate_expected results with states.py`.
   - Enter the incident angle and target reflection angle in the GUI.
   - Save the generated `states.txt` file anywhere you choose.
   - The script also saves `RIS_Scattering_Pattern.png` alongside the state file.

3. **Apply state file to the HFSS matrix**
   - Use `array diode changer.py` in HFSS to read the saved `states.txt` file.
   - The script updates each diode element to ON or OFF values based on the binary state map.
   - This produces the real HFSS model response for the selected steering state.

---

## 1. Create the 16x16 Matrix

### Option A — Automatic version (`Create matrix 16_16.py`)

This script uses **PyAEDT** to launch ANSYS Electronics Desktop, build the full 16x16 RIS matrix, assign boundaries, and save the AEDT project.

Features:
- Creates substrate boxes, ground planes, large/small patches, and diode rectangles for each cell.
- Assigns **PerfectE** to metal surfaces.
- Assigns **Lumped RLC** boundaries to diode patches.
- Saves the project as `matrix 16 by 16.aedt` on the Desktop.

Requirements:
- Ansys Electronics Desktop 2024 R1
- Python 3 with `pyaedt`

Install requirements:

```bash
pip install -r requirements.txt
```

Run:

```bash
python "Create matrix 16_16.py"
```

### Option B — Manual HFSS script (`old code for 16 by 16 matrix.py`)

This script is intended to run inside HFSS using the built-in scripting environment.
It works with any HFSS version that supports the AEDT scripting API.

How to run:
1. Open HFSS and your active design.
2. In HFSS, go to **Tools → Run Script**.
3. Choose `old code for 16 by 16 matrix.py`.

This builds the same 16x16 RIS matrix geometry and boundaries within the active HFSS project.

---

## 2. Generate Expected States and Pattern

### `Generate_expected results with states.py`

This script now has a small Tkinter GUI.

What it does:
- Takes incident and target angles from the user.
- Computes the required phase profile for the RIS.
- Decides each element as ON or OFF using calibrated effective phase values.
- Saves the 16x16 binary `states.txt` state matrix to a user-selected location.
- Simulates the predicted scattered field and saves `RIS_Scattering_Pattern.png` next to the saved state file.

Dependencies:
- `numpy`
- `matplotlib`
- `tkinter` (standard with Python on Windows)

How to run:

```bash
python "Generate_expected results with states.py"
```

Then:
- enter the incident angle,
- enter the target reflection angle,
- click **Generate and Save States**,
- choose the save location for `states.txt`.

Notes:
- `states.txt` contains a 16x16 matrix of `0` and `1` values.
- This is the theoretical or expected RIS state map before applying it to the real HFSS model.

---

## 3. Apply the Saved States in HFSS

### `array diode changer.py`

This HFSS script reads `states.txt` and updates the diode boundary conditions in the HFSS model accordingly.

What it does:
- Opens the current HFSS project and design.
- Reads the saved state matrix from `states.txt`.
- For each element in the 16x16 array:
  - if state is `1`, it sets the diode to ON-equivalent values.
  - if state is `0`, it sets the diode to OFF-equivalent values.
- Updates the lumped RLC boundary objects directly.

Important:
- The file path in `array diode changer.py` is currently hard-coded.
- Update `file_path` inside the script to point to your saved `states.txt` location before running it in HFSS.

How to run it:
1. Open the HFSS project containing the 16x16 RIS matrix.
2. Go to **Tools → Run Script**.
3. Select `array diode changer.py`.

This step converts the theoretical state file into a real HFSS model configuration.

---

## Recommended Workflow

1. Generate or open the RIS matrix model using `Create matrix 16_16.py` or `old code for 16 by 16 matrix.py`.
2. Run `Generate_expected results with states.py` and save the `states.txt` file.
3. Update `array diode changer.py` with the saved `states.txt` path.
4. Run `array diode changer.py` inside HFSS to apply the state map.
5. Run the HFSS simulation to observe the real result.

---

## Repository Structure

```
.
├── Create matrix 16_16.py                # Automatic PyAEDT HFSS matrix builder
├── old code for 16 by 16 matrix.py       # Manual HFSS script builder
├── Generate_expected results with states.py # GUI state generator and expected pattern simulator
├── array diode changer.py                # HFSS script to apply saved ON/OFF states
├── requirements.txt                      # Python dependencies for PyAEDT and plotting
├── README.md                             # This file
├── states.txt                            # Example saved state file (optional)
└── RIS_Scattering_Pattern.png            # Example expected scattering plot output
```

## Notes

- `Generate_expected results with states.py` now uses a GUI for easier operation.
- `states.txt` is the bridge between the expected-state generator and the HFSS diode-switching script.
- The project is structured to separate model creation, state generation, and HFSS state application.
