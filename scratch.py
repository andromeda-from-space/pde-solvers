import numpy as np

def tests_python():
    numSteps = 100
    for n in range(numSteps):
        print(n)

def tests_numpy():
    # Scratch code for testing various aspects of numpy
    x = np.array([1, 3, 3, 5])
    print("x[0]:", x[0])
    # Index splice to not include the borders
    print("x[1:-1]:", x[1:-1])
    # Index -1
    print("x[-1]:", x[-1])
    y = np.zeros(x.shape)
    print("y:", y)
    y[1:-1] = x[0:-2] - 2 * x[1:-1] + x[2:]
    print("y:", y)
    

if __name__ == "__main__":
    tests_python()