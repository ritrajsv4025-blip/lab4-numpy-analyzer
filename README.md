# Lab 4 – FPL19: NumPy Array Analyzer

Reads n integers (2 ≤ n ≤ 100), builds a NumPy array, and displays the maximum,
minimum, mean (2 decimals), elements at indices 1, 3, 5, ... (slicing), and the
array after adding 5 (vectorized).

## How to run
```
pip install numpy
python src/numpy_array_analyzer.py
```

## Sample 1
Input:
```
5
10 20 30 40 50
```
Output:
```
Array: [10 20 30 40 50]
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]
```

## Sample 2 (negatives and zero)
Input:
```
6
-4 7 0 -10 3 8
```
Output:
```
Array: [ -4   7   0 -10   3   8]
Maximum: 8
Minimum: -10
Mean: 0.67
Elements at indices 1, 3, 5, ...: [  7 -10   8]
Array after adding 5: [ 1 12  5 -5  8 13]
```

## Sample 3
Input:
```
4
0 0 0 0
```
Output:
```
Array: [0 0 0 0]
Maximum: 0
Minimum: 0
Mean: 0.00
Elements at indices 1, 3, 5, ...: [0 0]
Array after adding 5: [5 5 5 5]
```
