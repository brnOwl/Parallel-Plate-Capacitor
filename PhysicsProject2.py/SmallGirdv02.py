# Import libraries
import numpy as np
import matplotlib.pyplot as plt

# Creating Voltage Array
xVal = 4
yVal = 4
plotCount = xVal * yVal
b = [0,0,0,0,0,0,0,0,0,0,1,1]
V = [0] * (plotCount - 4)
print(b)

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
            if (4 * i + j) == k:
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

    for i in range(yVal):
        print(plotA3[k][i])
    print("-------------------")

g = 0
for k in range(plotCount):
    if k != 0 and k != xVal - 1 and k != plotCount - 1 and k != plotCount - xVal:
        for i in range(yVal):
            for j in range(xVal):
                if not (((i == 0) or i == (yVal - 1)) and ((j == 0) or j == (xVal - 1))):
                    plotA2[g].append(plotA3[k][i][j])
        g = g + 1

for i in range(plotCount-4):
    print(plotA2[i])
print("-------------------")

realArray = np.array(plotA2)
plotInverseA2 = np.linalg.inv(plotA2)

for i in range(plotCount-4):
    print(plotInverseA2[i])
print("-------------------")

matrixProduct = 0
for i in range(plotCount-4):
    matrixProduct = 0
    for j in range(plotCount-4):
        matrixProduct += (plotInverseA2[i][j]*b[j])
    V[i] = matrixProduct

print("V final: " + str(V))

plotV2 = [[]] * yVal
for i in range(yVal):
    plotV2[i] = []

j = 0
for i in range(plotCount-4):
    if (i == 0 or (i % 4) == 0) and (j == 0 or j == xVal - 1):
        plotV2[j].append(0)
    if len(plotV2[j]) == 4:
        j += 1
    plotV2[j].append(V[i])
    if len(plotV2[j]) == 4:
        j += 1
    if (i == 0 or (i % 4) == 0) and (j == 0 or j == xVal - 1):
        plotV2[j].append(0)
    if len(plotV2[j]) == 4:
        j += 1


for i in range(yVal):
    print(plotV2[i])

# Creating arrows
x = np.arange(0, 4)
y = np.arange(0, 4)

# Creating gradient
X, Y = np.meshgrid(x, y)
z = X + Y
dx, dy = np.gradient(z)

# Plot
# Creating plot
cm = plt.cm.get_cmap('jet')
fig, ax = plt.subplots(figsize=(10, 10))
ax.scatter(X, Y, c=z, cmap=cm)
ax.quiver(X, Y, dx, dy)

ax.xaxis.set_ticks([])
ax.yaxis.set_ticks([])

# show plot
plt.show()