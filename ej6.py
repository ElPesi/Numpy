import numpy as np

A = np.array([
    [1,2],
    [3,4]
])

B = np.array([
    [5,6],
    [16,12]
])

print(np.array(A) + np.array(B))
print(np.dot(A,B))