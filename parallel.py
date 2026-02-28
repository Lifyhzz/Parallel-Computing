from multiprocessing import Process, Queue
import time


def multiply_row(row_index, row_values, matrix_b, q):
    cols_b = len(matrix_b[0])
    result_row = []

    for j in range(cols_b):
        value = 0
        for k in range(len(row_values)):
            value += row_values[k] * matrix_b[k][j]
        result_row.append(value)

    print(f"Process row-{row_index}: {result_row}")
    q.put((row_index, result_row))


def parallel_multiply(A, B):
    q = Queue()
    processes = []

    for i, row in enumerate(A):
        p = Process(target=multiply_row, args=(i, row, B, q))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    result = [None] * len(A)

    while not q.empty():
        row_index, row_result = q.get()
        result[row_index] = row_result

    return result


if __name__ == "__main__":

    A = [
        [2, 3, 1],
        [4, 0, 5],
    ]

    B = [
        [1, 2],
        [3, 4],
        [5, 6],
    ]

    print("=== PARALLEL MATRIX MULTIPLICATION ===")
    print(f"A = {A}")
    print(f"B = {B}\n")

    start = time.time()
    result = parallel_multiply(A, B)
    execution_time = time.time() - start

    print("\nResult =", result)
    print("Execution Time =", execution_time, "seconds")