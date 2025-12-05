m, n = map(int, input().split())

matrix = []

for _ in range(m):
    row = list(map(int, input().split()))

    matrix.append(row)

for col, row in enumerate(matrix):
    if sum(row) % 2 != 0:
        print(col)  