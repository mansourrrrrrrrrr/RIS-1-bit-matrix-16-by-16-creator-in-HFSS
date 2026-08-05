# ----------------------------------------------
# 16x16 Unit Cell Matrix - Manual HFSS Script
# Run via: HFSS -> Tools -> Run Script -> select this file
# Works on any HFSS version (uses standard AEDT scripting API)
# ----------------------------------------------
import ScriptEnv
ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
oDesktop.RestoreWindow()
oProject = oDesktop.GetActiveProject()
oDesign = oProject.SetActiveDesign("HFSSDesign1")
oEditor = oDesign.SetActiveEditor("3D Modeler")
oModule = oDesign.GetModule("BoundarySetup")

# ------------------------------------------------------------
# 1. Define Design Variables programmatically
#    NOTE: You can change these values to suit your design.
# ------------------------------------------------------------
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
    oDesign.ChangeProperty(
        [
            "NAME:AllTabs",
            [
                "NAME:LocalVariableTab",
                [
                    "NAME:PropServers",
                    "LocalVariables"
                ],
                [
                    "NAME:NewProps",
                    [
                        "NAME:" + var_name,
                        "PropType:=", "VariableProp",
                        "UserUnits:=", "",
                        "Value:=", var_value
                    ]
                ]
            ]
        ]
    )

# ------------------------------------------------------------
# 2. Generate 16x16 Matrix
#    Objects are created directly with the correct name,
#    position, size, material and color (no rename/move steps).
# ------------------------------------------------------------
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

        # Substrate Box (directly with target name, position, size, material)
        oEditor.CreateBox(
            [
                "NAME:BoxParameters",
                "XPosition:=", "-Lu/2+" + str(dx) + "mm",
                "YPosition:=", "-WU/2+" + str(dy) + "mm",
                "ZPosition:=", "0mm",
                "XSize:=", "WU",
                "YSize:=", "Lu",
                "ZSize:=", "H"
            ],
            [
                "NAME:Attributes",
                "Name:=", sub_name,
                "Flags:=", "",
                "Color:=", "(143 175 143)",
                "Transparency:=", 0,
                "PartCoordinateSystem:=", "Global",
                "UDMId:=", "",
                "MaterialValue:=", '"Rogers RT/duroid 6002 (tm)"',
                "SurfaceMaterialValue:=", '""',
                "SolveInside:=", True,
                "IsMaterialEditable:=", True,
                "UseMaterialAppearance:=", False,
                "IsLightweight:=", False
            ]
        )

        # Ground Plane Rectangle
        oEditor.CreateRectangle(
            [
                "NAME:RectangleParameters",
                "IsCovered:=", True,
                "XStart:=", "-WU/2+" + str(dx) + "mm",
                "YStart:=", "-Lu/2+" + str(dy) + "mm",
                "ZStart:=", "0mm",
                "Width:=", "WU",
                "Height:=", "Lu",
                "WhichAxis:=", "Z"
            ],
            [
                "NAME:Attributes",
                "Name:=", gnd_name,
                "Flags:=", "",
                "Color:=", "(255 255 0)",
                "Transparency:=", 0,
                "PartCoordinateSystem:=", "Global",
                "UDMId:=", "",
                "MaterialValue:=", '"vacuum"',
                "SurfaceMaterialValue:=", '""',
                "SolveInside:=", True,
                "IsMaterialEditable:=", True,
                "UseMaterialAppearance:=", False,
                "IsLightweight:=", False
            ]
        )
        oModule.AssignPerfectE(
            [
                "NAME:" + gndperf,
                "Objects:=", [gnd_name],
                "InfGroundPlane:=", False
            ]
        )

        # Large Patch Rectangle
        oEditor.CreateRectangle(
            [
                "NAME:RectangleParameters",
                "IsCovered:=", True,
                "XStart:=", "-W1/2+" + str(dx) + "mm",
                "YStart:=", "-L1/2+" + str(dy) + "mm",
                "ZStart:=", "H",
                "Width:=", "W1",
                "Height:=", "L1",
                "WhichAxis:=", "Z"
            ],
            [
                "NAME:Attributes",
                "Name:=", largepatch_name,
                "Flags:=", "",
                "Color:=", "(255 255 0)",
                "Transparency:=", 0,
                "PartCoordinateSystem:=", "Global",
                "UDMId:=", "",
                "MaterialValue:=", '"vacuum"',
                "SurfaceMaterialValue:=", '""',
                "SolveInside:=", True,
                "IsMaterialEditable:=", True,
                "UseMaterialAppearance:=", False,
                "IsLightweight:=", False
            ]
        )
        oModule.AssignPerfectE(
            [
                "NAME:" + largeperf,
                "Objects:=", [largepatch_name],
                "InfGroundPlane:=", False
            ]
        )

        # Small Patch Rectangle
        oEditor.CreateRectangle(
            [
                "NAME:RectangleParameters",
                "IsCovered:=", True,
                "XStart:=", "-W2/2+" + str(dx) + "mm",
                "YStart:=", "L1/2+LD+" + str(dy) + "mm",
                "ZStart:=", "H",
                "Width:=", "W2",
                "Height:=", "L2",
                "WhichAxis:=", "Z"
            ],
            [
                "NAME:Attributes",
                "Name:=", smallpach_name,
                "Flags:=", "",
                "Color:=", "(255 255 0)",
                "Transparency:=", 0,
                "PartCoordinateSystem:=", "Global",
                "UDMId:=", "",
                "MaterialValue:=", '"vacuum"',
                "SurfaceMaterialValue:=", '""',
                "SolveInside:=", True,
                "IsMaterialEditable:=", True,
                "UseMaterialAppearance:=", False,
                "IsLightweight:=", False
            ]
        )
        oModule.AssignPerfectE(
            [
                "NAME:" + smallperf,
                "Objects:=", [smallpach_name],
                "InfGroundPlane:=", False
            ]
        )

        # Diode Left Rectangle
        oEditor.CreateRectangle(
            [
                "NAME:RectangleParameters",
                "IsCovered:=", True,
                "XStart:=", "-WD/2+" + str(dx) + "mm",
                "YStart:=", "L1/2+" + str(dy) + "mm",
                "ZStart:=", "H",
                "Width:=", "WD",
                "Height:=", "LD/2",
                "WhichAxis:=", "Z"
            ],
            [
                "NAME:Attributes",
                "Name:=", diodel_name,
                "Flags:=", "",
                "Color:=", "(255 255 0)",
                "Transparency:=", 0,
                "PartCoordinateSystem:=", "Global",
                "UDMId:=", "",
                "MaterialValue:=", '"vacuum"',
                "SurfaceMaterialValue:=", '""',
                "SolveInside:=", True,
                "IsMaterialEditable:=", True,
                "UseMaterialAppearance:=", False,
                "IsLightweight:=", False
            ]
        )

        dlx_begin = dx
        dly_begin = dy + 6.375
        dly_end = dy + 7.125
        xl_begin = str(dlx_begin) + "mm"
        yl_begin = str(dly_begin) + "mm"
        yl_end = str(dly_end) + "mm"

        oModule.AssignLumpedRLC(
            [
                "NAME:L+" + str(i) + "_" + str(j),
                "Objects:=", [diodel_name],
                [
                    "NAME:CurrentLine",
                    "Start:=", [xl_begin, yl_begin, "2.54mm"],
                    "End:=", [xl_begin, yl_end, "2.54mm"]
                ],
                "UseResist:=", True,
                "Resistance:=", "7ohm",
                "UseInduct:=", False,
                "UseCap:=", False
            ]
        )

        # Diode Right Rectangle
        oEditor.CreateRectangle(
            [
                "NAME:RectangleParameters",
                "IsCovered:=", True,
                "XStart:=", "-WD/2+" + str(dx) + "mm",
                "YStart:=", "L1/2+LD/2+" + str(dy) + "mm",
                "ZStart:=", "H",
                "Width:=", "WD",
                "Height:=", "LD/2",
                "WhichAxis:=", "Z"
            ],
            [
                "NAME:Attributes",
                "Name:=", dioder_name,
                "Flags:=", "",
                "Color:=", "(255 255 0)",
                "Transparency:=", 0,
                "PartCoordinateSystem:=", "Global",
                "UDMId:=", "",
                "MaterialValue:=", '"vacuum"',
                "SurfaceMaterialValue:=", '""',
                "SolveInside:=", True,
                "IsMaterialEditable:=", True,
                "UseMaterialAppearance:=", False,
                "IsLightweight:=", False
            ]
        )

        drx_begin = dx
        dry_begin = 7.125 + dy
        dry_end = 7.875 + dy
        xr_begin = str(drx_begin) + "mm"
        yr_begin = str(dry_begin) + "mm"
        yr_end = str(dry_end) + "mm"

        oModule.AssignLumpedRLC(
            [
                "NAME:R_" + str(i) + "_" + str(j),
                "Objects:=", [dioder_name],
                [
                    "NAME:CurrentLine",
                    "Start:=", [xr_begin, yr_begin, "2.54mm"],
                    "End:=", [xr_begin, yr_end, "2.54mm"]
                ],
                "UseResist:=", False,
                "UseInduct:=", True,
                "Inductance:=", "0.15nH",
                "UseCap:=", False
            ]
        )
