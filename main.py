import math
from finding_root import RootFinder
from integration import Integrator
from differentiation import Differentiator
from ode import euler_method, rk4_method
from linalg import gauss_elimination, lu_decomposition, matrix_inverse
from interpolation import lagrange_interpolation, least_squares_linear
from visualization import plot_root, plot_integral, plot_derivative, plot_ode, plot_least_squares


def main_menu():
    print("\n" + "="*50)
    print("      NUMERICAL METHODS LIBRARY - MAIN MENU")
    print("="*50)
    print("1. Root Finding Operations (Bisection, Newton, Secant)")
    print("2. Numerical Integration (Trapezoidal, Simpson)")
    print("3. Numerical Differentiation (1st & 2nd Derivatives)")
    print("4. Differential Equations (Euler, RK4)")
    print("5. Linear Algebra & Matrices")
    print("6. Interpolation & Curve Fitting")
    print("0. Exit")
    print("="*50)

def handle_root_finding():
    solver = RootFinder()
    print("\n--- Root Finding Module ---")
    expr = input("Enter function (e.g., x**2 - 2): ")
    f = lambda x: eval(expr)
    
    print("1. Bisection\n2. Newton-Raphson\n3. Secant")
    choice = input("Select method: ")
    
    result = None
    if choice == '1':
        a = float(input("Enter lower bound (a): "))
        b = float(input("Enter upper bound (b): "))
        result = solver.bisection(f, a, b)
        print(f"Result: {result}")
    elif choice == '2':
        x0 = float(input("Enter initial guess: "))
        df_expr = input("Enter derivative (e.g., 2*x): ")
        df = lambda x: eval(df_expr)
        result = solver.newton_raphson(f, df, x0)
        print(f"Result: {result}")
    elif choice == '3':
        x0 = float(input("Enter first guess: "))
        x1 = float(input("Enter second guess: "))
        result = solver.secant_method(f, x0, x1)
        print(f"Result: {result}")
        
    # GÖRSELLEŞTİRME KISMI
    if result is not None:
        show_plot = input("Do you want to see the graph? (y/n): ").strip().lower()
        if show_plot == 'y':
            plot_root(f, result, result - 5, result + 5)

def handle_integration():
    calc = Integrator()
    print("\n--- Numerical Integration Module ---")
    expr = input("Enter function (e.g., x**2): ")
    f = lambda x: eval(expr)
    a = float(input("Lower limit: "))
    b = float(input("Upper limit: "))
    n = int(input("Number of intervals (n): "))
    
    trap_res = calc.trapezoidal_rule(f, a, b, n)
    print(f"Trapezoidal Result: {trap_res}")
    
    if n % 2 == 0:
        print(f"Simpson's 1/3 Result: {calc.simpson_rule(f, a, b, n)}")
    else:
        print("Simpson's Rule skipped (n must be even).")
        
    # GÖRSELLEŞTİRME KISMI
    show_plot = input("Do you want to see the integral area? (y/n): ").strip().lower()
    if show_plot == 'y':
        plot_integral(f, a, b, n)

def handle_differentiation():
    diff = Differentiator()
    print("\n--- Numerical Differentiation Module ---")
    expr = input("Enter function (e.g., exp(x)): ")
    f = lambda x: eval(expr, {"x": x, "exp": math.exp, "sin": math.sin, "cos": math.cos, "math": math})
    x_val = float(input("Point to differentiate at (x): "))
    
    central_diff = diff.central_difference(f, x_val)
    print(f"Forward Difference: {diff.forward_difference(f, x_val)}")
    print(f"Backward Difference: {diff.backward_difference(f, x_val)}")
    print(f"Central Difference: {central_diff}")
    print(f"Second Derivative: {diff.second_derivative(f, x_val)}")
    
    # GÖRSELLEŞTİRME KISMI
    show_plot = input("Do you want to see the tangent line? (y/n): ").strip().lower()
    if show_plot == 'y':
        # Hassasiyeti yüksek olduğu için central difference'ı baz alıyoruz
        plot_derivative(f, x_val, central_diff)

def handle_ode():
    print("\n--- Differential Equations Module ---")
    expr = input("Enter derivative function dy/dt (e.g., -y or -2*y + t): ")
    f = lambda t, y: eval(expr, {"t": t, "y": y, "math": math, "exp": math.exp, "sin": math.sin, "cos": math.cos})
    
    y0 = float(input("Enter initial value for y (y0): "))
    t0 = float(input("Enter start time (t0): "))
    t_end = float(input("Enter end time (t_end): "))
    h = float(input("Enter step size (h): "))
    
    t_euler, y_euler = euler_method(f, y0, t0, t_end, h)
    t_rk4, y_rk4 = rk4_method(f, y0, t0, t_end, h)
    
    print(f"\n{'Time (t)':<10} | {'Euler (y)':<15} | {'RK4 (y)':<15}")
    print("-" * 45)
    for i in range(len(t_euler)):
        print(f"{t_euler[i]:<10.2f} | {y_euler[i]:<15.4f} | {y_rk4[i]:<15.4f}")
        
    # GÖRSELLEŞTİRME KISMI
    show_plot = input("\nDo you want to see the graph? (y/n): ").strip().lower()
    if show_plot == 'y':
        plot_ode(t_euler, y_euler, y_rk4)

def handle_linalg():
    print("\n--- Linear Algebra & Matrices Module ---")
    print("1. Solve System of Linear Equations (Ax = b)")
    print("2. LU Decomposition (A = LU)")
    print("3. Matrix Inversion (A^-1)")
    choice = input("Select operation: ")

    try:
        n = int(input("Enter matrix dimension (n for n x n): "))
        print("Enter matrix A row by row (space separated, e.g., '2 1 -1'):")
        A = []
        for i in range(n):
            row = list(map(float, input(f"Row {i+1}: ").split()))
            if len(row) != n:
                print(f"Error: You must enter exactly {n} numbers.")
                return
            A.append(row)

        if choice == '1':
            print("Enter vector b (space separated):")
            b = list(map(float, input("b: ").split()))
            if len(b) != n:
                print(f"Error: Vector b must have {n} elements.")
                return
            x = gauss_elimination(A, b)
            print("\nSolution Vector x:")
            for i, val in enumerate(x):
                print(f"x[{i}] = {val:.4f}")

        elif choice == '2':
            L, U = lu_decomposition(A)
            print("\nLower Matrix (L):")
            for row in L:
                print("  ".join([f"{val:8.4f}" for val in row]))
            print("\nUpper Matrix (U):")
            for row in U:
                print("  ".join([f"{val:8.4f}" for val in row]))

        elif choice == '3':
            inv_A = matrix_inverse(A)
            print("\nInverse Matrix (A^-1):")
            for row in inv_A:
                print("  ".join([f"{val:8.4f}" for val in row]))
        else:
            print("Invalid operation choice.")

    except Exception as e:
        print(f"\nError: {e}")

def handle_interpolation():
    print("\n--- Interpolation & Curve Fitting Module ---")
    try:
        print("Enter data points separated by spaces.")
        x_points = list(map(float, input("Enter x points: ").split()))
        y_points = list(map(float, input("Enter y points: ").split()))
        
        print("\n1. Lagrange Interpolation (Find y for a specific x)")
        print("2. Least Squares (Find best fit line y = mx + c)")
        choice = input("Select operation: ")
        
        if choice == '1':
            x_val = float(input("Enter the x value to interpolate: "))
            y_val = lagrange_interpolation(x_points, y_points, x_val)
            print(f"\nInterpolated value at x = {x_val} is y = {y_val:.4f}")
            
        elif choice == '2':
            m, c = least_squares_linear(x_points, y_points)
            print(f"\nBest Fit Line Equation: y = {m:.4f}x + {c:.4f}")

            show_plot = input("Do you want to see the graph? (y/n): ").strip().lower()
            if show_plot == 'y':
                plot_least_squares(x_points, y_points, m, c)
            
        else:
            print("Invalid choice.")
            
    except Exception as e:
        print(f"\nError: {e}")

def main():
    while True:
        main_menu()
        choice = input("Your choice: ")
        
        if choice == '1':
            handle_root_finding()
        elif choice == '2':
            handle_integration()
        elif choice == '3':
            handle_differentiation()
        elif choice == '4':
            handle_ode()
        elif choice == '5':
            handle_linalg()
        elif choice == '6':
            handle_interpolation()
        elif choice == '0':
            print("Exiting library. Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()