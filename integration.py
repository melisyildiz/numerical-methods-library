
import math

class Integrator:

    """
    Numerical Integration Module
    This class provides methods to approximate the definite integral of a function.
    """

    def __init__(self):
        """
        Initializes the Integrator class.
        """
        pass

    def trapezoidal_rule(self, func, a, b, n):
        """
        Approximates the integral of 'func' from 'a' to 'b' using the Trapezoidal Rule.
        
        Parameters:
        func (function): The mathematical function to integrate.
        a (float): Lower limit of integration.
        b (float): Upper limit of integration.
        n (int): Number of sub-intervals (panels). Higher 'n' results in better accuracy.
        
        Formula: (h/2) * [f(a) + 2*f(x1) + 2*f(x2) + ... + f(b)]
        """
        

        h = (b - a) / n
        
        # Start with the average of the first and last function values
        # These are weighted by 1/2 in the trapezoidal formula
        total_sum = (func(a) + func(b)) / 2.0 
        
        # Sum the function values at each internal point
        # These points are weighted by 1 because they are shared by two trapezoids
        for i in range(1, n):
            x_i = a + i * h
            total_sum += func(x_i)
            
        # Final result is the total sum multiplied by the step size
        integral_result = total_sum * h
        return integral_result



    def simpson_rule(self, func, a, b, n):
            """
            Approximates the integral using Simpson's 1/3 Rule.
            
            Parameters:
            func : The function to integrate
            a    : Lower limit
            b    : Upper limit
            n    : Number of intervals (MUST be even)
            """
            if n % 2 != 0:
                print("Error: n must be an even number for Simpson's 1/3 Rule.")
                return None
                
            h = (b - a) / n
            
            total_sum = func(a) + func(b)
            
            for i in range(1, n):
                x_i = a + i * h
                
                if i % 2 != 0:
                    total_sum += 4 * func(x_i) 
                else:
                    total_sum += 2 * func(x_i) 
                    
            return (h / 3) * total_sum


# compare func

def compare_integration_methods():
    """
    Compares Trapezoidal and Simpson's methods using sin(x) function.
    Analytical integral of sin(x) from 0 to Pi is exactly 2.0.
    """
    calc = Integrator()
    f = lambda x: math.sin(x)
    a, b = 0, math.pi
    exact_value = 2.0

    print("\n" + "="*75)
    print(f"{'n':<5} | {'Trapezoidal':<15} | {'Simpson':<15} | {'Trap Error':<12} | {'Simp Error':<12}")
    print("-" * 75)

    #testing for different n values
    for n in [2, 4, 10, 20, 50, 100]:
        trap_res = calc.trapezoidal_rule(f, a, b, n)
        simp_res = calc.simpson_rule(f, a, b, n)
        
        #calculating mistakes
        trap_err = abs(exact_value - trap_res)
        simp_err = abs(exact_value - simp_res)

        print(f"{n:<5} | {trap_res:<15.6f} | {simp_res:<15.6f} | {trap_err:<12.2e} | {simp_err:<12.2e}")
    print("="*75 + "\n")

if __name__ == "__main__":
    
    #Thanks to this line, I can compare my methods by running only this file when developing my library.  However, when I add this file to my main library (main.py) after,
    # this comparison table will not appear on the main screen unless I want it to. In other words, it ensures that the code runs only during the 'debug' phase.


    print("RUNNING BASIC TESTS...")
    
    calc = Integrator()
    f_test = lambda x: x**2
    print(f"Test x^2 (n=10): {calc.simpson_rule(f_test, 0, 3, 10)}")
    
    print("\nRUNNING COMPARISON ANALYSIS (sin(x) from 0 to Pi)...")
    compare_integration_methods()