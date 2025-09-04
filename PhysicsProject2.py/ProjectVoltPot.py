# Import libraries
import numpy as np
import csv

# Creating Voltage Array
xVal = 230
yVal = 135
plotCount = xVal * yVal
b = []

plotB = [[]] * yVal
for i in range(yVal):
    plotB[i] = [0] * xVal

# Capacitor x's
cX1 = xVal * 0.2
cX2 = xVal * 0.8
cLen = xVal * 0.8 - xVal * 0.2

# Capacitor y's
c1Y = yVal * 0.6
c2Y = yVal * 0.4

for i in range(yVal):
    for j in range(xVal):
        # ----------------------Edit Voltage
        # ---------------------- Small Grid Voltages
        """if i == yVal-1:
            plotB[i][j] = 1"""
        # --------------------- Large Grid Voltages
        if i == c1Y and cX2 > j > cX1:
            plotB[i][j] = 1
        if i == c2Y and cX2 > j > cX1:
            plotB[i][j] = -1


for i in range(yVal):
    for j in range(xVal):
        if not (((i == 0) or i == (yVal - 1)) and ((j == 0) or j == (xVal - 1))):
            b.append(plotB[i][j])

V = [0] * (plotCount - 4)

plotA3 = [[]] * plotCount
plotA2 = [[]] * (plotCount-4)
for i in range(plotCount-4):
    plotA2[i] = []

for k in range(plotCount):
    plotA3[k] = [[]] * yVal

    for i in range(yVal):
        plotA3[k][i] = [0] * xVal

    for i in range(yVal):
        for j in range(xVal):
            if (xVal * i + j) == k:
                if (i == 0) or i == (yVal - 1) or (j == 0) or j == (xVal - 1):
                    plotA3[k][i][j] = 1
                    if j == 0:
                        plotA3[k][i][j + 1] = -1
                    elif j == (xVal - 1):
                        plotA3[k][i][j - 1] = -1
                else:
                    plotA3[k][i][j] = -4
                    plotA3[k][i + 1][j] = 1
                    plotA3[k][i - 1][j] = 1
                    plotA3[k][i][j + 1] = 1
                    plotA3[k][i][j - 1] = 1
    if (k / plotCount / 0.1) % .1 < 0.001:
        print(k/plotCount)
g = 0
for k in range(plotCount):
    if k != 0 and k != xVal - 1 and k != plotCount - 1 and k != plotCount - xVal:
        for i in range(yVal):
            for j in range(xVal):
                if not (((i == 0) or i == (yVal - 1)) and ((j == 0) or j == (xVal - 1))):
                    plotA2[g].append(plotA3[k][i][j])
        g = g + 1
    if (k / plotCount / 0.1) % .1 < 0.001:
        print(k/plotCount)

realArray = np.array(plotA2)
plotInverseA2 = np.linalg.inv(realArray)

matrixProduct = 0
for i in range(plotCount-4):
    matrixProduct = 0
    for j in range(plotCount-4):
        matrixProduct += (plotInverseA2[i][j]*b[j])
    V[i] = matrixProduct
    if (i / plotCount / 0.1) % .1 < 0.001:
        print(i/plotCount)

plotV2 = [[]] * yVal
for i in range(yVal):
    plotV2[i] = [0] * xVal

k = 0
for i in range(yVal):
    for j in range(xVal):
        if ((i == 0) or i == (yVal - 1)) and ((j == 0) or j == (xVal - 1)):
            plotV2[i][j] = 0
        else:
            plotV2[i][j] = V[k]
            k += 1

with open('VoltageData.csv', 'w', newline='') as f:
    # Writer
    writer = csv.writer(f)
    writer.writerows(plotV2)

