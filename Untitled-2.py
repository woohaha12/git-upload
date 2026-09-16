import copy

a= [[1,2],[3,4]]
b = copy.deepcopy(a)
a[1].append(5)
print(a)  # Output: [[1, 2], [3, 4, 5]]
print(b)  # Output: [[1, 2], [3, 4]]
