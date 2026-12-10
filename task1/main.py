import math


def print_matrix(matrix, title):
    """Виведення матриці на екран у зручному табличному вигляді."""
    print(title)
    for row in matrix:
        print(" ".join(f"{val:5d}" for val in row))
    print()


def sort_columns_insertion(matrix):
    """
    Сортування елементів кожного стовпця матриці
    за зростанням методом вставки (Insertion Sort).
    """
    rows = len(matrix)
    cols = len(matrix[0])
    sorted_matrix = [row[:] for row in matrix]

    for j in range(cols):
        for i in range(1, rows):
            key = sorted_matrix[i][j]
            k = i - 1
            while k >= 0 and sorted_matrix[k][j] > key:
                sorted_matrix[k + 1][j] = sorted_matrix[k][j]
                k -= 1
            sorted_matrix[k + 1][j] = key

    return sorted_matrix


def calc_f_i(matrix):
    """
    Обчислення f_i(a_ij) — суми елементів у кожному рядку
    над головною діагоналлю матриці (індекс стовпця j > i).
    """
    f_values = []
    cols = len(matrix[0])

    for i in range(len(matrix)):
        if i + 1 < cols:
            row_sum = sum(matrix[i][i + 1 :])
            f_values.append(row_sum)

    return f_values


def calc_F(f_values):
    """
    Обчислення F(f_i(a_ij)) — середнього геометричного значення f_i(a_ij).
    """
    if not f_values:
        return 0.0

    n = len(f_values)
    product = math.prod(f_values)

    if product < 0 and n % 2:
        return -((-product) ** (1 / n))
    return abs(product) ** (1 / n)


def main():
    A = [
        [31, 65, -83, -2, -85],
        [9, -2, 11, -4, 70],
        [52, 73, -8, -1, 60],
        [57, 83, -1, 82, 50],
        [1, -3, -2, 78, -9],
    ]

    print_matrix(A, "Початкова матриця A:")

    sorted_A = sort_columns_insertion(A)
    print_matrix(
        sorted_A,
        "Відсортована матриця A (стовпці за зростанням методом вставки):",
    )

    f_values = calc_f_i(sorted_A)
    print("Значення f_i(a_ij) (суми елементів над головною діагоналлю):")
    for idx, val in enumerate(f_values):
        print(f"  f_{idx} = {val}")
    print()

    F_result = calc_F(f_values)
    print(
        f"Значення функції F(f_i(a_ij)) (середнє геометричне): {F_result:.4f}"
    )


if __name__ == "__main__":
    main()
