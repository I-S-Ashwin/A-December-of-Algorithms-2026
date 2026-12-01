n = int(input())
points = list(map(int, input().split()))
target = int(input())

seen = {}
count = 0

for j in range(2, n):
    prev = points[j - 2]
    seen[prev] = seen.get(prev, 0) + 1
    need = target - points[j]
    if need in seen:
        count += seen[need]

print(count)
