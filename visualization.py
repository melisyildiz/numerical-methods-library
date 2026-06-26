import numpy as np
import matplotlib.pyplot as plt

def plot_root(f, root, x_start, x_end):
    """Fonksiyonu çizer ve bulunan kökü kırmızı bir nokta ile işaretler."""
    x = np.linspace(x_start, x_end, 400)
    y = [f(val) for val in x]
    
    plt.figure(figsize=(8, 5))
    plt.plot(x, y, label="f(x)", color="blue")
    plt.axhline(0, color="black", linewidth=1) 
    
 
    if root is not None:
        plt.scatter([root], [f(root)], color="red", s=50, zorder=5, label=f"Kök: {root:.4f}")
        
    plt.title("Finding Root")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_integral(f, a, b, n):
    """Fonksiyonu çizer ve hesaplanan integral alanını taralı olarak gösterir."""
    margin = (b - a) * 0.2
    x = np.linspace(a - margin, b + margin, 400)
    y = [f(val) for val in x]
    
    plt.figure(figsize=(8, 5))
    plt.plot(x, y, label="f(x)", color="blue")
    plt.axhline(0, color="black", linewidth=1)
    
    
    ix = np.linspace(a, b, max(n, 100))
    iy = [f(val) for val in ix]
    plt.fill_between(ix, iy, alpha=0.4, color="orange", label="Integration")
    
    plt.title("Numerical Integration")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_derivative(f, x0, derivative_value):
    """Fonksiyonu çizer ve x0 noktasındaki teğet doğrusunu ekler."""
    x = np.linspace(x0 - 3, x0 + 3, 400)
    y = [f(val) for val in x]
    
    plt.figure(figsize=(8, 5))
    plt.plot(x, y, label="f(x)", color="blue")
    
    # Teğet denklemi: y - y0 = m * (x - x0) => y = m * (x - x0) + y0
    y0 = f(x0)
    y_tangent = [derivative_value * (val - x0) + y0 for val in x]
    
   
    plt.plot(x, y_tangent, '--', color="red", label=f"Tangent (Slope: {derivative_value:.4f})")
    plt.scatter([x0], [y0], color="black", s=50, zorder=5, label=f"Point: ({x0}, {y0:.2f})")
    
    plt.title("Numerical Derivation")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True)
    plt.ylim(min(y) - abs(min(y))*0.2, max(y) + abs(max(y))*0.2)
    plt.show()

def plot_ode(t_values, y_euler, y_rk4, exact_func=None):
    """Euler ve RK4 yöntemlerini, varsa analitik çözümle karşılaştırmalı olarak çizer."""
    plt.figure(figsize=(8, 5))
    
    # Euler ve RK4 çizimleri
    if y_euler:
        plt.plot(t_values, y_euler, 'o-', label="Euler Method", color="red", markersize=6)
    if y_rk4:
        plt.plot(t_values, y_rk4, 's-', label="RK4 Method", color="green", markersize=6)
        

    if exact_func:
        t_exact = np.linspace(min(t_values), max(t_values), 200)
        y_exact = [exact_func(t) for t in t_exact]
        plt.plot(t_exact, y_exact, '-', label="Real Solution", color="blue", linewidth=2, zorder=1)
        
    plt.title("Euler and RK4 Methods")
    plt.xlabel("Time (t)")
    plt.ylabel("Solution Value (y)")
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_least_squares(x_points, y_points, m, c):
    """Veri noktalarını ve hesaplanan en uygun doğruyu çizer."""
    plt.figure(figsize=(8, 5))
    plt.scatter(x_points, y_points, color='red', label='Data Points', zorder=5)
    
    # Doğruyu çizmek için x aralığı belirle
    x_line = np.linspace(min(x_points)-1, max(x_points)+1, 100)
    y_line = m * x_line + c
    plt.plot(x_line, y_line, color='blue', label=f'Slope: y = {m:.4f}x + {c:.4f}')
    
    plt.title("Linear Curve Fitting Using the Least Squares Method")
    plt.xlabel("x Values")
    plt.ylabel("y Values")
    plt.legend()
    plt.grid(True)
    plt.show()