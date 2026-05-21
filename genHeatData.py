import matplotlib.pyplot as plt
import numpy as np
import math

def main():
    #---- INITIALIZATIONS -----
    # Number of points for plotting
    numPoints = 101
    # Left boundary
    x0 = 0.0
    # Right boundary
    xf = 1.0
    # The spatial step
    dx = (xf - x0) / (numPoints - 1)
    # Mean
    mu = (xf + x0) / 2.
    # Sigma (standard deviation) for initial normalization
    sigma = 0.1
    sigmaSquare = sigma * sigma
    # Number of steps
    numSteps = 1000
    # Time step - arbitrary, but numSteps * dt gives the final time, with units it will make sense
    # See math for constraints
    #dt = 0.1
    # The multiplicative factor for the stepping algorithm
    #derFactor = dt / (dx * dx)
    # Note derFactor gets unstable for certain decimal values
    derFactor = 0.5
    dt = derFactor * dx * dx
    # Final time based on time step
    tf = dt * numSteps


    # Initial data
    # linspace - num is number of points, not number of spaces
    x = np.linspace(start=x0, stop=xf, num=numPoints)
    # All of the data for the simulation
    fData = np.zeros((numSteps + 1, numPoints))
    # Normal curve
    fData[0, :] = np.exp(-np.square(x - mu)/(2. * sigmaSquare)) / (math.sqrt(2. * math.pi * sigmaSquare))
    """
    # Square wave
    fData[0, :] = np.zeros((1, numPoints))
    finalIndex = math.floor(numPoints / 2)
    fData[0, :finalIndex] = 3.95
    """
    """
    # Triangle wave
    for i in range(0, numPoints):
        if(i * dx < 0.25):
            fData[0, i] = (3.95 / 0.25) * i*dx
        elif(i * dx < 0.5):
            fData[0, i] = -(3.95 / 0.25) * (i*dx - 0.25) + 3.95
        elif(i * dx < 0.75):
            fData[0, i] = (3.95 / 0.25) * (i*dx - 0.5)
        else:
            fData[0, i] = -(3.95 / 0.25) * (i*dx - 0.75) + 3.95
    """

    #----- SIMULATE -----
    for n in range(numSteps):
        # Left boundary
        fData[n + 1, 0] = fData[n, 0] + (fData[n, 1] - fData[n, 0]) * derFactor
        
        # Center terms
        fData[n + 1, 1:-1] = fData[n, 1:-1] + (fData[n, 0:-2] - 2 * fData[n, 1:-1] + fData[n, 2:]) * derFactor
    
        # Right boundary
        fData[n + 1, -1] = fData[n, -1] + (-fData[n, -1] + fData[n, -2]) * derFactor

    #---- OUTPUT DATA -----
    np.save("heatdata", fData)

    """
    # Some plotting functions
    fig, ax = plt.subplots()
    ax.set(xlim=[x0, xf], ylim=[0, math.ceil(fmax)])

    ax.plot(x, fData[-1, :])

    plt.show()
    """

if __name__ == "__main__":
    main()