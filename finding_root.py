import time

"""
Numerical Methods Library: Root Finding Module
Developed by: Melis Yıldız
Description: This module contains various iterative methods to find the roots 
of non-linear equations.
"""

class RootFinder:

    #constructor(these settings loading otomatically when every function call)
    def __init__(self, tolerance=0.0001, max_iterations=100):
        self.tol = tolerance
        self.max_iter = max_iterations
        self.data = {} # "method_name": wasted time

    
    #bisection(values are positive or negative(both of them))
    def bisection(self, func, a, b):
        print(f"\n--- Starting Bisection Method ---")
        start = time.perf_counter()
        
        # Check if the signs at boundaries are opposite
        if func(a) * func(b) >= 0:  #our functions must be different signs
            print("Error: Sign does not change between 'a' and 'b'.")
            return None

        for iteration in range(1, self.max_iter + 1):
            midpoint = (a + b) / 2
            f_mid = func(midpoint)
            
            print(f"Iter {iteration}: x = {midpoint:.6f}, f(x) = {f_mid:.6f}")

            # If the midpoint is the root or the interval is small enough, stop
            if abs(f_mid) < self.tol or (b - a) / 2 < self.tol:
                taked_time = time.perf_counter() - start
                self.data["Bisection"] = taked_time
                return midpoint

            # Decide the new interval
            if func(a) * f_mid < 0:
                b = midpoint
            else:
                a = midpoint
        taked_time = time.perf_counter() - start
        self.data["Bisection"] = taked_time
        return midpoint

    def newton_raphson(self, func, dfunc, x):
        print(f"\n--- Starting Newton-Raphson Method ---")
        start = time.perf_counter()
        
        for iteration in range(1, self.max_iter + 1):
            f_x = func(x)
            df_x = dfunc(x)

            if abs(df_x) < 1e-10: # Avoid division by zero
                print("Error: Derivative is too small. Method fails.")
                return None

            # Formula: x_new = x - f(x)/f'(x)
            #That famous formula we see in mathematics is reduced here to a single line. 
            # f_x is the value of the function, and df_x is the value of its derivative.
            x_new = x - (f_x / df_x)
            
            print(f"Iter {iteration}: x = {x_new:.6f}, f(x) = {func(x_new):.6f}")

            if abs(x_new - x) < self.tol:
                taked_time = time.perf_counter() - start
                self.data["Newton Raphson"] = taked_time
                return x_new
            
            x = x_new
            
        taked_time = time.perf_counter() - start
        self.data["Newton Raphson"] = taked_time
        return x

    def secant_method(self, func, x_0, x_1):
        print(f"\n--- Starting Secant Method ---")
        start = time.perf_counter()

        for iteration in range(1, self.max_iter + 1):
            fx_0 = func(x_0)
            fx_1 = func(x_1)

            if abs(fx_1 - fx_0) < 1e-10:
                print("Error: Division by zero in Secant method.")
                return None

            # Secant Formula
            #The fx_1 - fx_0 part in the denominator actually represents the change in our function.
            # Our code uses this difference to decide the next step.
            x_new = x_1 - fx_1 * (x_1 - x_0) / (fx_1 - fx_0)
            
            print(f"Iter {iteration}: x = {x_new:.6f}, f(x) = {func(x_new):.6f}")

            if abs(x_new - x_1) < self.tol:
                taked_time = time.perf_counter() - start
                self.data["Secant"] = taked_time
                return x_new
            
            x_0, x_1 = x_1, x_new
            
        taked_time = time.perf_counter() - start
        self.data["Secant"] = taked_time
        return x_1

# def first_func(x):
#     return x**2 - 2

# def second_func(x):
#     return 2*x

# TEST AREA
if __name__ == "__main__":
    f = lambda x: x**2 - 2
    df = lambda x: 2*x

    solver = RootFinder(tolerance=0.0001, max_iterations=100)

    # 1. Bisection
    # res_bi = solver.bisection(first_func, 1, 2)
    res_bi = solver.bisection(f, 1, 2)

    print(f"Bisection Result: {res_bi}")
    print('-'*50)

    # 2. Newton-Raphson
    # res_nr = solver.newton_raphson(first_func, second_func, 1.5)
    res_nr = solver.newton_raphson(f, df, 1.5)
    print(f"Newton Result: {res_nr}")
    print('-'*50)

    # 3. Secant
    # res_sec = solver.secant_method(first_func, 1, 2)
    res_sec = solver.secant_method(f, 1, 2)
    print(f"Secant Result: {res_sec}")
    print('-'*50, '\n')

    for method_name, taked_time in solver.data.items():
        print(f"{method_name} takes {int(taked_time*10**9)} ns")
