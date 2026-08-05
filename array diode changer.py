# -*- coding: utf-8 -*-
# HFSS Script to automate lumped diode switching based on states.txt
import ScriptEnv
ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
oDesktop.RestoreWindow()

# Dynamic project and design retrieval
oProject = oDesktop.GetActiveProject()
oDesign = oProject.GetActiveDesign()
oModule = oDesign.GetModule("BoundarySetup")

# Diode Equivalent Circuit Values
R_on = "7Ohm"
L_on = "0.15nH"
R_off = "487kOhm"
C_off = "26.5fF"
L_off = "0.065nH"

# Absolute path with forward slashes to avoid \u escape errors
file_path = u"C:/Users/Mansour/Desktop/Engineering/project/hfss/final designes/Ris final scatterde wave/Ris final scatterde wave/states.txt"

# Read binary states from the file
states = []
with open(file_path, "r") as f:
	for line in f:
		if line.strip():
			row = [int(val) for val in line.split()]
			states.append(row)

# Apply boundary condition updates directly without redrawing current lines
for i in range(1, 17):
	for j in range(1, 17):
		state = states[j-1][i-1]
		if state == 1:
			R = R_on
			UseCap = False
			C = C_off
			L = L_on
		else:
			R = R_off
			UseCap = True
			C = C_off
			L = L_off

		L_name = "L+" + str(i) + "_" + str(j)
		R_name = "R_" + str(i) + "_" + str(j)

		# Edit L_name electrical properties directly
		oModule.EditLumpedRLC(L_name, 
			[
				"NAME:" + L_name,
				"UseResist:=" , True,
				"Resistance:=" , R,
				"UseInduct:=" , False,
				"UseCap:="    , UseCap,
				"Capacitance:=" , C
			])

		# Edit R_name electrical properties directly
		oModule.EditLumpedRLC(R_name, 
			[
				"NAME:" + R_name,
				"UseResist:=" , False,
				"UseInduct:=" , True,
				"Inductance:=" , L,
				"UseCap:="    , False
			])