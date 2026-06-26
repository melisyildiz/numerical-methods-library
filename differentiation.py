import math

class Differentiator:
    """
    Numerical Differentiation Module
    Provides methods to approximate the first and second derivatives of a function.
    """

    def __init__(self, h=1e-5):
        """
        Initializes the differentiator with a step size 'h'.
        h (float): The step size used for finite difference approximations.
        """
        self.h = h

    def forward_difference(self, func, x):
        """Calculates the first derivative using Forward Difference Method."""
        return (func(x + self.h) - func(x)) / self.h

    def backward_difference(self, func, x):
        """Calculates the first derivative using Backward Difference Method."""
        return (func(x) - func(x - self.h)) / self.h

    def central_difference(self, func, x):
        """Calculates the first derivative using Central Difference Method (Most accurate)."""
        return (func(x + self.h) - func(x - self.h)) / (2 * self.h)

    def second_derivative(self, func, x):
        """
        Calculates the second derivative using the Central Second Difference formula.
        Formula: (f(x+h) - 2f(x) + f(x-h)) / h^2
        """
        return (func(x + self.h) - 2 * func(x) + func(x - self.h)) / (self.h**2)


def run_differentiation_analysis():
    """
    Analyzes and compares different numerical differentiation methods.
    Test function: f(x) = e^x, at x=1.0. 
    The exact derivative of e^x is e^x.
    """
    calc = Differentiator(h=1e-5)
    f = lambda x: math.exp(x)
    x_val = 1.0
    exact_val = math.exp(1.0) # Exact derivative of e^x at x=1 is e^1

    print("\n" + "="*85)
    print(f"DIFFERENTIATION ANALYSIS FOR f(x) = e^x at x = {x_val}")
    print(f"Exact Analytical Value: {exact_val:.10f}")
    print("="*85)
    print(f"{'Method':<25} | {'Result':<18} | {'Absolute Error':<15}")
    print("-" * 85)

    # Dictionary of methods to test
    methods = {
        "Forward Difference": calc.forward_difference,
        "Backward Difference": calc.backward_difference,
        "Central Difference": calc.central_difference
    }

    for name, method in methods.items():
        res = method(f, x_val)
        error = abs(exact_val - res)
        print(f"{name:<25} | {res:<18.10f} | {error:<15.2e}")

    # Second Derivative Test
    sec_res = calc.second_derivative(f, x_val)
    sec_error = abs(exact_val - sec_res) # For e^x, second derivative is also e^x
    print("-" * 85)
    print(f"{'Second Derivative':<25} | {sec_res:<18.10f} | {sec_error:<15.2e}")
    print("="*85 + "\n")


if __name__ == "__main__":
    # Start the analysis when the script is run
    run_differentiation_analysis()