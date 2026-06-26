# Numerical Methods Library

This project is a comprehensive and modular Numerical Methods Library developed in Python to solve complex analytical problems commonly encountered in engineering and science.

The project provides a user-friendly console interface and can display mathematical results through graphical visualizations.

# Features and Modules

The library consists of the following six main mathematical modules:

1. **Root Finding
-Bisection Method
-Newton-Raphson Method
-Secant Method
2. **Numerical Integration
-Trapezoidal Rule
-Simpson’s 1/3 Rule
3. **Numerical Differentiation
-Forward Difference Method
-Backward Difference Method
-Central Difference Method
-Second-Order Derivative
4. **Ordinary Differential Equations (ODEs)
-Euler Method
-Fourth-Order Runge-Kutta (RK4) Method
5. **Linear Algebra
-Gaussian Elimination (with Partial Pivoting)
-LU Decomposition
-Matrix Inversion
6. **Interpolation and Curve Fitting
-Lagrange Interpolation
-Linear Curve Fitting Using the Least Squares Method

# Requirements

To run this project, Python 3.x must be installed on your system. The following libraries are required for numerical computations and plotting:

- 'numpy'
- 'matplotlib'

Install the required libraries using:

- 'pip install numpy matplotlib'

# Usage

Open a terminal or command prompt, navigate to the project directory, and run the main Python file:

- 'python main.py'

When the application starts, an interactive main menu will appear. Select the desired module by entering its number, then follow the on-screen instructions to enter the required functions and parameters (for example, x**2 - 4 or exp(x)).

After the calculation is completed, the program will ask whether you want to display the results as a graph.

# Notes
-The results of root-finding, numerical integration, and differential equation calculations can be visualized using Matplotlib, making the analysis easier.
-When entering trigonometric or logarithmic functions, use the standard Python function names, such as sin(x) and exp(x).