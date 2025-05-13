import numpy as np
from scipy.optimize import minimize

def objective_function(x):
    return (x - 3)**2

initial_guess = 0

result = minimize(objective_function, initial_guess)

print("saitekikai:", result.x)
print("saishouti:", result.fun)