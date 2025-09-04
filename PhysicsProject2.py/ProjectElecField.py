import numpy as np
import csv

inputV = []

# Import data from VoltageData.csv
with open("VoltageData.csv", 'r') as file:
    csvReader = csv.reader(file)
    for row in csvReader:
        # print(row)
        inputV.append(row)

# Plot Length and Width
xVal = len(inputV[0])
yVal = len(inputV)

for j in range(yVal):
    for i in range(xVal):
        inputV[j][i] = float(inputV[j][i])

Ex1, Ey1 = np.gradient(inputV)
Ex1 = abs(Ex1)
Ey1 = abs(Ey1)

Ex2 = [[]] * (yVal - 1)
Ey2 = [[]] * (yVal - 1)
plotE2 = [[]] * (yVal - 1)
for i in range(yVal - 1):
    Ex2[i] = [0] * (xVal - 1)
    Ey2[i] = [0] * (xVal - 1)
    plotE2[i] = [0] * (xVal - 1)

for j in range(yVal - 1):
    for i in range(xVal - 1):
        Ex2[j][i] = 0.5 * (Ex1[j][i] + Ex1[j + 1][i])
        Ey2[j][i] = 0.5 * (Ey1[j][i] + Ey1[j][i + 1])

for j in range(yVal - 1):
    for i in range(xVal - 1):
        plotE2[j][i] = Ex2[j][i] + Ey2[j][i]

with open('ElecFieldData.csv', 'w', newline='') as f:
    # Writer
    writer = csv.writer(f)
    writer.writerows(plotE2)
