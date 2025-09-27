data = input().split()
N = int(data[0])
L = int(data[1])
K = int(data[2])

total_weight = N * (2 * L + (N - 1) * K) // 2

print(total_weight)