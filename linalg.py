def gauss_elimination(A, b):
   
    n = len(b)
    M = [row[:] for row in A]
    y = b[:]

    for k in range(n):
        max_row = k
        for i in range(k + 1, n):
            if abs(M[i][k]) > abs(M[max_row][k]):
                max_row = i
                
        M[k], M[max_row] = M[max_row], M[k]
        y[k], y[max_row] = y[max_row], y[k]
        
        if M[k][k] == 0:
            raise ValueError("Error: The matrix is singular. The system does not have a unique solution.")

        for i in range(k + 1, n):
            factor = M[i][k] / M[k][k]
            for j in range(k, n):
                M[i][j] -= factor * M[k][j]
            y[i] -= factor * y[k]

    x = [0 for _ in range(n)]
    for i in range(n - 1, -1, -1):
        sum_ax = sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (y[i] - sum_ax) / M[i][i]

    return x


def lu_decomposition(A):
   
    n = len(A)
    L = [[0.0] * n for _ in range(n)]
    U = [[0.0] * n for _ in range(n)]

    for i in range(n):
      
        for k in range(i, n):
            sum_val = sum(L[i][j] * U[j][k] for j in range(i))
            U[i][k] = A[i][k] - sum_val

       
        for k in range(i, n):
            if i == k:
                L[i][i] = 1.0 
            else:
                sum_val = sum(L[k][j] * U[j][i] for j in range(i))
                if U[i][i] == 0:
                    raise ValueError("Error: A zero was found on the diagonal of the U matrix. LU decomposition cannot be performed.")
                L[k][i] = (A[k][i] - sum_val) / U[i][i]

    return L, U


def matrix_inverse(A):
 
    n = len(A)
   
    I = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    inverse_cols = []

   
    for i in range(n):
        col_I = [I[j][i] for j in range(n)]
        try:
            col_solution = gauss_elimination(A, col_I)
            inverse_cols.append(col_solution)
        except ValueError:
            raise ValueError("Error: The matrix is not invertible (its determinant is zero).")

  
    inv_A = [[inverse_cols[j][i] for j in range(n)] for i in range(n)]
    return inv_A