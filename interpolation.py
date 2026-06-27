def lagrange_interpolation(x_points, y_points, x_val):
   
    n = len(x_points)
    if n != len(y_points):
        raise ValueError("Error: The x and y lists must have the same length.")
        
    result = 0.0

    for i in range(n):
        term = y_points[i]
        for j in range(n):
            if i != j:
  
                if x_points[i] == x_points[j]:
                    raise ValueError("Error: The x values must be distinct.")
                term = term * (x_val - x_points[j]) / (x_points[i] - x_points[j])
        result += term

    return result


def least_squares_linear(x_points, y_points):
   
    n = len(x_points)
    if n != len(y_points):
        raise ValueError("Error: The x and y lists must have the same length.")
        
    sum_x = sum(x_points)
    sum_y = sum(y_points)
    sum_xy = sum(x * y for x, y in zip(x_points, y_points))
    sum_x2 = sum(x**2 for x in x_points)

    m_denominator = n * sum_x2 - sum_x**2
    if m_denominator == 0:
        raise ValueError("Error: All x values cannot be the same. The line cannot be fitted..")

    # Formüller: m = (n*Σxy - Σx*Σy) / (n*Σx^2 - (Σx)^2), c = (Σy - m*Σx) / n
    m = (n * sum_xy - sum_x * sum_y) / m_denominator
    c = (sum_y - m * sum_x) / n

    return m, c