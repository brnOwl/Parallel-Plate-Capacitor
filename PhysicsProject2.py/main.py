# Import libraries
import numpy as np
import matplotlib.pyplot as plt

# Creating arrows
x = np.arange(0, 230)
y = np.arange(0, 135)

# Creating gradient
X, Y = np.meshgrid(x, y)
z = Y + X
dx, dy = np.gradient(z)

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
x1 = np.linspace(0, 230, 230)
y1 = np.linspace(0, 135, 135)

X1, X2 = np.meshgrid(x1, y1)
Y = X1 + X1

cm = plt.cm.get_cmap('jet')
plt.scatter(X1, X2, c=Y, cmap=cm)
plt.title('Electric Potential around Two Capacitors')
plt.show()
# Plot the electric field distribution
# var = plt.figure
# voltage = v_now
# [ex, ey]=plt.gradient(v);
# quiver(-ex,-ey);  # Quiver command creates a plot, E=-grad(V), hence the negative sign
"""