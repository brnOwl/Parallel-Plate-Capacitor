# Import libraries
import numpy as np
import matplotlib.pyplot as plt


def sor_solver(A, b, omega, initial_guess, convergence_criteria):
    """
    This is an implementation of the pseudo-code provided in the Wikipedia article.
    Arguments:
        A: nxn numpy matrix.
        b: n dimensional numpy vector.
        omega: relaxation factor.
        initial_guess: An initial solution guess for the solver to start with.
        convergence_criteria: The maximum discrepancy acceptable to regard the current solution as fitting.
    Returns:
        phi: solution vector of dimension n.
    """
    step = 0
    phi = initial_guess[:]
    residual = np.linalg.norm(np.matmul(A, phi) - b)  # Initial residual
    while residual > convergence_criteria:
        for i in range(A.shape[0]):
            sigma = 0
            for j in range(A.shape[1]):
                if j != i:
                    sigma += A[i, j] * phi[j]
            phi[i] = (1 - omega) * phi[i] + (omega / A[i, i]) * (b[i] - sigma)
        residual = np.linalg.norm(np.matmul(A, phi) - b)
        step += 1
        # print("Step {} Residual: {:10.6g}".format(step, residual))
    return phi


# Creating Voltage Array
xVal = 3
yVal = 100
plotCount = xVal * yVal
seqb = []

# Important PHYS variables
t = np.cos(np.pi / xVal) + np.cos(np.pi / yVal)
omega = (8.0 - np.sqrt(64.0 - 16.0 * pow(t, 2)) / pow(t, 2))

plotB = [[]] * yVal
for i in range(yVal):
    plotB[i] = [0] * xVal

for i in range(yVal):
    for j in range(xVal):
        # ----------------------Edit Voltage
        if i == yVal - 1:
            plotB[i][j] = 1

g = 0
for i in range(yVal):
    for j in range(xVal):
        if not (((i == 0) or i == (yVal - 1)) and ((j == 0) or j == (xVal - 1))):
            seqb.append(plotB[i][j])
# print(plotB)
# print(seqb)

V = [0] * (plotCount - 4)

plotA3 = [[]] * plotCount
plotA2 = [[]] * (plotCount - 4)
for i in range(plotCount - 4):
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
"""
realArray = np.array(plotA2)
plotInverseA2 = np.linalg.inv(realArray)

for i in range(plotCount-4):
    print(plotInverseA2[i])
print("-------------------")

matrixProduct = 0
for i in range(plotCount - 4):
    matrixProduct = 0
    for j in range(plotCount - 4):
        matrixProduct += (plotInverseA2[i][j] * seqb[j])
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

print()
for i in range(yVal):
    print(plotV2[i])
    

# Creating arrows
x = np.arange(0, xVal)
y = np.arange(0, yVal)

# Creating gradient
X, Y = np.meshgrid(x, y)
# z = plotV2
dx, dy = np.gradient(z)

# Plot
# Creating plot
cm = plt.cm.get_cmap('jet')
fig, ax = plt.subplots(figsize=(10, 10))
# ax.scatter(X, Y, c=z, cmap=cm)
ax.quiver(X, Y, dx, dy)

ax.xaxis.set_ticks([])
ax.yaxis.set_ticks([])

# show plot
# plt.show()
"""
# An example case that mirrors the one in the Wikipedia article
residual_convergence = 10e-6
omega = 1.96  # Relaxation factor

A = np.array(plotA2)

b = np.array(seqb)

initial_guess = np.zeros(xVal * yVal - 4)

phi = sor_solver(A, b, omega, initial_guess, residual_convergence)
print(phi)
"""