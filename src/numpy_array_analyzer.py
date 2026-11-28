import numpy as np

n = int(input())
values = list(map(int, input().split()))

if not (2 <= n <= 100):
    print("Error: n must be between 2 and 100.")
elif len(values) != n:
    print(f"Error: expected {n} integers, got {len(values)}.")
else:
    arr = np.array(values)

    print("Array:", arr)
    print("Maximum:", arr.max())
    print("Minimum:", arr.min())
    print(f"Mean: {arr.mean():.2f}")
    print("Elements at indices 1, 3, 5, ...:", arr[1::2])
    print("Array after adding 5:", arr + 5)
