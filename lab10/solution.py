import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    table = np.arange(rows * columns).reshape(rows, columns)
    return table.tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    array = np.array(matrix)
    part = array[row_start:row_stop, column_start:column_stop]
    return part.tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    result = np.array(matrix).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()


def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    mat = np.array(matrix)
    vec = np.array(vector)
    result = mat @ vec
    return result.tolist()


def matrix_multiply(
    left: list[list[float]], right: list[list[float]]
) -> list[list[float]]:
    left_mat = np.array(left)
    right_mat = np.array(right)
    result = left_mat @ right_mat
    return result.tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    array = np.array(matrix)
    return array.T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    mat = np.array(matrix)
    vec = np.array(vector)
    solution = np.linalg.solve(mat, vec)
    return np.round(solution, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    array = np.array(tensor)
    mean_array = array.mean(axis=-1)
    return mean_array.tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    point_a = np.array(first)
    point_b = np.array(second)
    distance = np.linalg.norm(point_a - point_b)
    return round(float(distance), 6)
