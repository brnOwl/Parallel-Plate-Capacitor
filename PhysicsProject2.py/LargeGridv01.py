# Import libraries
import numpy as np
import matplotlib.pyplot as plt


# Creating Voltage Array
xVal = 50
yVal = 50
plotCount = xVal * yVal
b = []

# Capacitor x's
cX1 = xVal * 0.2
cX2 = xVal * 0.8
cLen = xVal * 0.8 - xVal * 0.2

# Capacitor y's
c1Y = yVal * 0.6
c2Y = yVal * 0.4

plotB = [[]] * yVal
for i in range(yVal):
    plotB[i] = [0] * xVal

for i in range(yVal):
    for j in range(xVal):
        # ----------------------Edit Voltage
        if i == c1Y and cX2 > j > cX1:
            plotB[i][j] = 1
        if i == c2Y and cX2 > j > cX1:
            plotB[i][j] = -1

g = 0
for i in range(yVal):
    for j in range(xVal):
        if not (((i == 0) or i == (yVal - 1)) and ((j == 0) or j == (xVal - 1))):
            b.append(plotB[i][j])
# print(plotB)
# print(b)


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
            # print("k:" + str(k) + " i,j:" + str(i) + str(j))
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
    """
    for i in range(yVal):
        print(plotA3[k][i])
    print("-------------------")
    """

g = 0
for k in range(plotCount):
    if k != 0 and k != xVal - 1 and k != plotCount - 1 and k != plotCount - xVal:
        for i in range(yVal):
            for j in range(xVal):
                if not (((i == 0) or i == (yVal - 1)) and ((j == 0) or j == (xVal - 1))):
                    plotA2[g].append(plotA3[k][i][j])
        g = g + 1
"""
for i in range(plotCount-4):
    print(plotA2[i])
print("-------------------")
print(plotA2)
"""

realArray = np.array(plotA2)
plotInverseA2 = np.linalg.inv(realArray)

"""for i in range(plotCount-4):
    print(plotInverseA2[i])
print("-------------------")
"""
matrixProduct = 0
for i in range(plotCount-4):
    matrixProduct = 0
    for j in range(plotCount-4):
        matrixProduct += (plotInverseA2[i][j]*b[j])
    V[i] = matrixProduct

# print("V final: " + str(V))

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
"""
print()
for i in range(yVal):
    print(plotV2[i])
"""

# Creating Plot
x = np.arange(0, xVal)
y = np.arange(0, yVal)
X, Y = np.meshgrid(x, y)
z = plotV2

# Plot
# Creating plot
cm = plt.cm.get_cmap('jet_r')
fig, ax = plt.subplots(figsize=(10, 10))
ax.scatter(X, Y, c=z, cmap=cm)

# Creating Quiver
x = np.arange(0, xVal)
y = np.arange(0, yVal)
X, Y = np.meshgrid(x, y)
dy, dx = np.gradient(z)
ax.quiver(X, Y, dx, dy)

# Add rectangles to show capacitor bars
rect = plt.Rectangle((cX1, c1Y), cLen, 1)
rect.set_color("black")
plt.gca().add_patch(rect)
rect = plt.Rectangle((cX1, c2Y), cLen, 1)
rect.set_color("black")
plt.gca().add_patch(rect)


ax.xaxis.set_ticks([])
ax.yaxis.set_ticks([])

# show plot
plt.show()
