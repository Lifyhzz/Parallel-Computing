import time

def serial_multiply(A, B):
    result = []
    for i in range(len(A)):
        row_result = []
        for j in range(len(B[0])):
            value = 0
            for k in range(len(A[0])):
                value += A[i][k] * B[k][j]
            row_result.append(value)
        result.append(row_result)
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

    print("=== SEQUENTIAL MATRIX MULTIPLICATION ===")
    print(f"A = {A}")
    print(f"B = {B}\n")

    start = time.time()
    result = serial_multiply(A, B)
    execution_time = time.time() - start

    print("Result =", result)
    print(f"Execution Time = {execution_time:.6f} seconds")