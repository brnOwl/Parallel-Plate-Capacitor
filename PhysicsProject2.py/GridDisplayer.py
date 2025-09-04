import numpy as np
import matplotlib.pyplot as plt

import csv


def every_second_element(values):
    second_values = []

    for index in range(1, len(values), 5):
        second_values.append(values[index])

    return second_values


inputV = []
inputE = []

# Import data from VoltageData.csv
with open("VoltageData.csv", 'r') as file:
    csvReader = csv.reader(file)
    for row in csvReader:
        # print(row)
        inputV.append(row)

with open("ElecFieldData.csv", 'r') as file:
    csvReader = csv.reader(file)
    for row in csvReader:
        # print(row)
        inputE.append(row)

# Plot Length and Width
xVal = len(inputV[0])
yVal = len(inputV)

for j in range(yVal):
    for i in range(xVal):
        inputV[j][i] = float(inputV[j][i])

for j in range(yVal - 1):
    for i in range(xVal - 1):
        inputE[j][i] = float(inputE[j][i])

# Capacitor x's
cX1 = xVal * 0.2
cX2 = xVal * 0.8
cLen = xVal * 0.8 - xVal * 0.2

# Capacitor y's
c1Y = yVal * 0.6
c2Y = yVal * 0.4

# Plot 1

# Creating Plot
x = np.arange(0, xVal)
y = np.arange(0, yVal)
X, Y = np.meshgrid(x, y)

# Color Map
z = inputV
cm = plt.cm.get_cmap('jet_r')
fig, ax = plt.subplots(figsize=(23, 13))
ax.scatter(X, Y, c=z, cmap=cm)

# Arrow Map
x = np.arange(0, xVal)
y = np.arange(0, yVal)
X, Y = np.meshgrid(x, y)
X2 = every_second_element(X)
Y2 = every_second_element(Y)
dy, dx = np.gradient(z)
dy2 = every_second_element(dy)
dx2 = every_second_element(dx)
ax.quiver(X2, Y2, dx2, dy2, scale=50, width=0.001)

# Add rectangles to show capacitor bars

rect = plt.Rectangle((cX1, c1Y), cLen, 1)
rect.set_color("black")
plt.gca().add_patch(rect)
rect = plt.Rectangle((cX1, c2Y), cLen, 1)
rect.set_color("black")
plt.gca().add_patch(rect)

# Add ticks to the plot
ax.xaxis.set_ticks([])
ax.yaxis.set_ticks([])

# Plot 2

# Creating Plot
x = np.arange(0, (xVal - 1))
y = np.arange(0, (yVal - 1))
X, Y = np.meshgrid(x, y)

# Color Map
z = inputE
cm = plt.cm.get_cmap('jet')
fig2, ax = plt.subplots(figsize=(23, 13))
ax.scatter(X, Y, c=z, cmap=cm)

# Arrow Map
x = np.arange(0, (xVal - 1))
y = np.arange(0, (yVal - 1))
X, Y = np.meshgrid(x, y)
X2 = every_second_element(X)
Y2 = every_second_element(Y)
dy, dx = np.gradient(z)
dy2 = every_second_element(dy)
dx2 = every_second_element(dx)
ax.quiver(X2, Y2, dx2, dy2, scale=10, width=0.001)

# Capacitors

rect = plt.Rectangle((cX1, c1Y), cLen, 1)
rect.set_color("black")
plt.gca().add_patch(rect)
rect = plt.Rectangle((cX1, c2Y), cLen, 1)
rect.set_color("black")
plt.gca().add_patch(rect)

# show plot
plt.show()
