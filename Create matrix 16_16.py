# ----------------------------------------------
# Optimized PyAEDT Script for 16x16 Unit Cell Matrix
# ANSYS Electronics Desktop / HFSS
# ----------------------------------------------
from ansys.aedt.core import Hfss
import os

def build_matrix():
    # 1. Initialize HFSS Session (UI visible with non_graphical=False)
    print("Connecting to ANSYS Electronics Desktop...")
    project_name = "matrix 16 by 16"
    project_dir = os.path.join(os.path.expanduser("~"), "Desktop")
    hfss = Hfss(
        project=project_name,
        non_graphical=False,
        new_desktop=True,
    )
    print("HFSS Session initialized successfully.")

    # 2. Define Design Variables
    # NOTE: You can change these values to suit your design.
    variables = {
        "Lu": "25.85mm",
        "WU": "25.85mm",
        "H": "2.54mm",
        "W1": "14mm",
        "L1": "12.75mm",
        "W2": "5mm",
        "L2": "1.8mm",
        "WD": "0.7mm",
        "LD": "1.5mm",
    }

    for var_name, var_value in variables.items():
        hfss[var_name] = var_value

    # Numeric values (in mm) used for computing current-line coordinates.
    # Keep in sync with the design variables above.
    L1 = 12.75
    LD = 1.5
    H = 2.54

    print("Design variables created successfully.")

    # 3. Generate 16x16 Matrix
    for i in range(1, 17):
        for j in range(1, 17):
            gnd_name = "Gnd_" + str(i) + "_" + str(j)
            sub_name = "sub_" + str(i) + "_" + str(j)
            diodel_name = "Diode_L_" + str(i) + "_" + str(j)
            dioder_name = "Diode_R_" + str(i) + "_" + str(j)
            largepatch_name = "LargePatch_" + str(i) + "_" + str(j)
            smallpach_name = "SmallPatch_" + str(i) + "_" + str(j)
            gndperf = "PerfE1_" + str(i) + "_" + str(j)
            largeperf = "PerfE2_" + str(i) + "_" + str(j)
            smallperf = "PerfE3_" + str(i) + "_" + str(j)

            dx = (i - 8.5) * 25.85
            dy = (j - 8.5) * 25.85

            # Substrate Box
            sub_box = hfss.modeler.create_box(
                origin=["-Lu/2+" + str(dx) + "mm", "-WU/2+" + str(dy) + "mm", "0mm"],
                sizes=["WU", "Lu", "H"],
                name=sub_name,
                material="Rogers RT/duroid 6002 (tm)",
                transparency=0
            )
            sub_box.color = (143, 175, 143)

            # Ground Plane Rectangle
            gnd_rect = hfss.modeler.create_rectangle(
                orientation="XY",
                origin=["-WU/2+" + str(dx) + "mm", "-Lu/2+" + str(dy) + "mm", "0mm"],
                sizes=["WU", "Lu"],
                name=gnd_name,
                transparency=0
            )
            gnd_rect.color = (255, 255, 0)
            hfss.assign_perfecte_to_sheets(gnd_name, name=gndperf)

            # Large Patch Rectangle
            large_rect = hfss.modeler.create_rectangle(
                orientation="XY",
                origin=["-W1/2+" + str(dx) + "mm", "-L1/2+" + str(dy) + "mm", "H"],
                sizes=["W1", "L1"],
                name=largepatch_name,
                transparency=0
            )
            large_rect.color = (255, 255, 0)
            hfss.assign_perfecte_to_sheets(largepatch_name, name=largeperf)

            # Small Patch Rectangle
            small_rect = hfss.modeler.create_rectangle(
                orientation="XY",
                origin=["-W2/2+" + str(dx) + "mm", "L1/2+LD+" + str(dy) + "mm", "H"],
                sizes=["W2", "L2"],
                name=smallpach_name,
                transparency=0
            )
            small_rect.color = (255, 255, 0)
            hfss.assign_perfecte_to_sheets(smallpach_name, name=smallperf)

            # Diode Left Rectangle
            diodel_rect = hfss.modeler.create_rectangle(
                orientation="XY",
                origin=["-WD/2+" + str(dx) + "mm", "L1/2+" + str(dy) + "mm", "H"],
                sizes=["WD", "LD/2"],
                name=diodel_name,
                transparency=0
            )
            diodel_rect.color = (255, 255, 0)

            dlx_begin = dx
            dly_begin = dy + L1 / 2.0
            dly_end = dy + L1 / 2.0 + LD / 2.0

            hfss.assign_lumped_rlc_to_sheet(
                diodel_name,
                start_direction=[[dlx_begin, dly_begin, H], [dlx_begin, dly_end, H]],
                resistance=7,
                name="L+" + str(i) + "_" + str(j)
            )

            # Diode Right Rectangle
            dioder_rect = hfss.modeler.create_rectangle(
                orientation="XY",
                origin=["-WD/2+" + str(dx) + "mm", "L1/2+LD/2+" + str(dy) + "mm", "H"],
                sizes=["WD", "LD/2"],
                name=dioder_name,
                transparency=0
            )
            dioder_rect.color = (255, 255, 0)

            drx_begin = dx
            dry_begin = dy + L1 / 2.0 + LD / 2.0
            dry_end = dy + L1 / 2.0 + LD

            hfss.assign_lumped_rlc_to_sheet(
                dioder_name,
                start_direction=[[drx_begin, dry_begin, H], [drx_begin, dry_end, H]],
                inductance=0.15e-9,
                name="R_" + str(i) + "_" + str(j)
            )

    print("16x16 Matrix successfully generated in HFSS!")
    hfss.save_project(os.path.join(project_dir, project_name + ".aedt"))
    hfss.release_desktop(False, False)

if __name__ == "__main__":
    build_matrix()
