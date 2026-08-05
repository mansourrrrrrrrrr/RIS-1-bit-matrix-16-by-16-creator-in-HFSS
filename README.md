# PyAEDT HFSS 16x16 Unit Cell Matrix Automation

## Overview

This project automates Ansys Electronics Desktop (AEDT) HFSS using the PyAEDT Python package. The provided script generates a 16x16 matrix of unit cells, including substrate blocks, ground planes, patch structures, and diode elements, then saves the HFSS project for further analysis.

## Prerequisites

- Ansys Electronics Desktop 2024 or newer with HFSS installed.
- Python 3.8+ (recommended 3.9 or newer).
- The `pyaedt` package installed in the Python environment.
- A valid AEDT license and access to the AEDT installation path from the same Windows system.

## Installation

1. Create a Python virtual environment:

```bash
python -m venv .venv
```

2. Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Script Architecture

The main script is `Create matrix 16_16.py`.

### Key steps in the script

1. **Initialize AEDT/HFSS session**
   - Creates a new HFSS project using `Hfss(project=..., non_graphical=False, new_desktop=True)`.

2. **Define design variables**
   - Sets HFSS design variables such as `Lu`, `WU`, `H`, `W1`, `L1`, `W2`, `L2`, `WD`, and `LD`.
   - These control unit cell dimensions and spacing.

3. **Generate a 16x16 matrix**
   - Iterates over 16 rows and 16 columns.
   - For each cell, the script creates:
     - a substrate box,
     - a ground plane rectangle,
     - a large patch rectangle,
     - a small patch rectangle,
     - two diode rectangles with lumped RLC assignments.

4. **Boundary and lumped element assignments**
   - Assigns perfect electric conductor boundaries to patches and ground planes.
   - Adds lumped RLC elements to the diode regions.

5. **Save and close**
   - Saves the AEDT project to the desktop as `matrix 16 by 16.aedt`.
   - Releases the AEDT desktop session.

## How to Run

From the project directory in an activated virtual environment:

```bash
python "Create matrix 16_16.py"
```

The script launches AEDT in UI mode, builds the 16x16 unit cell array, saves the project file, and then releases the session.

## Notes

- The generated HFSS project is saved to your desktop by default.
- Modify the `variables` dictionary in the script to adjust geometry dimensions.
- If AEDT fails to launch, verify the license and installation path.
