# Import libraries
import numpy as np
import matplotlib.pyplot as plt

# Creating arrows
x = np.arange(0, 4)
y = np.arange(0, 4)

# Creating Voltage Array
xVal = 4
yVal = 4
plotCount = xVal * yVal
vertCount = xVal - 2
horiCount = yVal - 2
idPlot = []
reducedPlot = []

AV = [[]] * yVal
for i in range(yVal):
    AV[i] = [0] * xVal

aV = [[]] * (plotCount - 4)
for i in range(plotCount-4):
    aV[i] = [0] * (plotCount-4)

bV = [0] * plotCount
# AV = [[0] * plotCount] * plotCount

for i in range(yVal):
    for j in range(xVal):
        if ((i == 0) or i == (yVal - 1)) and ((j == 0) or j == (xVal - 1)):
            AV[i][j] = -1
        else:
            AV[i][j] = 4 * i + j
            reducedPlot.append(AV[i][j])
            if (not i == 0) and (not i == (yVal - 1)) and (not j == 0) and (not j == (xVal - 1)):
                idPlot.append(-4)
            else:
                idPlot.append(0)

for g in range(plotCount-4):
    for k in range(plotCount-4):
        if reducedPlot[k] == reducedPlot[g]:
            if idPlot[k] == -4:
                aV[g][k] = (-4)
                aV[g][k-1] = 1
                aV[g][k+1] = 1
                aV[g][k] = 1
                aV[g][k] = 1
            else:
                aV[g][k] = 1

for i in range(yVal):
    print(AV[i])

print()
print(str(reducedPlot) + "\n")
print(str(idPlot) + "\n")

for i in range(plotCount-4):
    print(aV[i])
"""
        if (not i == 0) and (not i == (yVal - 1)) and (not j == 0) and (not j == (xVal - 1)):
            AV[i][j] = 4 * i + j
"""

# xV[0] = 3
# print(xV)
# print(bV)
"""
# Creating gradient
X, Y = np.meshgrid(x, y)
z = Y + X
dx, dy = np.gradient(z)
print(z)

# Creating plot
cm = plt.cm.get_cmap('jet')
fig, ax = plt.subplots(figsize=(10, 10))
ax.scatter(X, Y, c=z, cmap=cm)
ax.quiver(X, Y, dx, dy)

ax.xaxis.set_ticks([])
ax.yaxis.set_ticks([])

# show plot
plt.show()
"""