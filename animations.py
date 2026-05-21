import matplotlib.pyplot as plt
import numpy as np
import math

import matplotlib.animation as animation

# Create the figure
fig, ax = plt.subplots()

# Number of points for plotting
numPoints = 101
# Left boundary
x0 = 0.0
# Right boundary
xf = 1.0
# The x data
x = np.linspace(x0, xf, numPoints)
# Load the data
f = np.load("heatdata.npy")
fmax = math.ceil(np.max(f))

# Initial plot
lines = ax.plot(x, f[0, :])
line = lines[0]
ax.set(xlim=[x0, xf], ylim=[0, fmax], xlabel="x", ylabel="$\Phi$")
ax.legend()

def update(frame):
    # update the line plot:
    line.set_ydata(f[frame, :])

    return line
    
ani = animation.FuncAnimation(fig=fig, func=update, frames=1001, interval=30)
plt.show()