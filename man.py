# ###
# def read_equations():
#     print("Enter coefficients for the equations:")
#     print("Format: ax + by + cz = d\n")

#     matrix = []

#     for i in range(3):
#         print(f"Equation {i+1}:")
#         a = float(input("a: "))
#         b = float(input("b: "))
#         c = float(input("c: "))
#         d = float(input("d: "))
#         matrix.append([a, b, c, d])
#         print()

#     return matrix


# def print_matrix(mat, title):
#     print(title)
#     for row in mat:
#         print([round(x, 3) for x in row])
#     print()


# def gauss_elimination(mat):
#     n = 3

#     for i in range(n):
#         # Pivot check
#         if mat[i][i] == 0:
#             for j in range(i+1, n):
#                 if mat[j][i] != 0:
#                     mat[i], mat[j] = mat[j], mat[i]
#                     break

#         if mat[i][i] == 0:
#             continue

#         # Make pivot = 1
#         pivot = mat[i][i]
#         for k in range(4):
#             mat[i][k] /= pivot

#         # Eliminate below
#         for j in range(i+1, n):
#             factor = mat[j][i]
#             for k in range(4):
#                 mat[j][k] -= factor * mat[i][k]

#     # Back substitution
#     for i in range(n-1, -1, -1):
#         for j in range(i-1, -1, -1):
#             factor = mat[j][i]
#             for k in range(4):
#                 mat[j][k] -= factor * mat[i][k]

#     return mat


# def analyze_solution(mat):
#     rank_coeff = 0
#     rank_aug = 0

#     for row in mat:
#         if row[0] != 0 or row[1] != 0 or row[2] != 0:
#             rank_coeff += 1
#         if row[0] != 0 or row[1] != 0 or row[2] != 0 or row[3] != 0:
#             rank_aug += 1

#     if rank_coeff != rank_aug:
#         print("❌ System has NO solution.")
#     elif rank_coeff < 3:
#         print("⚠️ System has INFINITELY MANY solutions.")
#     else:
#         print("✅ Unique solution:")
#         print(f"x = {round(mat[0][3], 3)}")
#         print(f"y = {round(mat[1][3], 3)}")
#         print(f"z = {round(mat[2][3], 3)}")


# def main():
#     matrix = read_equations()

#     print_matrix(matrix, "Augmented Matrix [A | B]:")

#     reduced = gauss_elimination(matrix)

#     print_matrix(reduced, "Row Reduced Form:")

#     analyze_solution(reduced)


# main() 
import sympy as sp

def get_matrix():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print("\nEnter matrix values row-wise:")
    data = []

    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        if len(row) != cols:
            print("❌ Error: Column count mismatch.")
            exit()
        data.append(row)

    return sp.Matrix(data)

def analyze_matrix(A):
    print("\nMatrix A:")
    print(A)

    # Row Space
    row_space = A.rowspace()
    print("\n--- ROW SPACE ---")
    print("Basis:")
    for v in row_space:
        print(v)
    print("Dimension:", len(row_space))

    # Column Space
    col_space = A.columnspace()
    print("\n--- COLUMN SPACE ---")
    print("Basis:")
    for v in col_space:
        print(v)
    print("Dimension:", len(col_space))

    # Null Space
    null_space = A.nullspace()
    print("\n--- NULL SPACE ---")
    if null_space:
        print("Basis:")
        for v in null_space:
            print(v)
        print("Dimension:", len(null_space))
    else:
        print("Only Zero Vector")
        print("Dimension: 0")

def main():
    A = get_matrix()
    analyze_matrix(A)

if __name__ == "__main__":
    main()
