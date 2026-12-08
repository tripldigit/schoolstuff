"""
Filename: 3x3gridcalculator.py
Author: <Al Gburi, Osamah>
Created: <12/08/2026>
Instructor: Burgess
"""

L = []
a = 0
m = 1
L2 = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

print("Grid:")

for i in range(len(L2)):
    for j in range(len(L2)):
        print(L2[i][j], end=" ")
    print()
    for j in range(len(L2)):
        a += L2[j][i]
    for j in range(len(L2)):
        m *= L2[j][i]

print("Sum: ", a)
print("Product: ", m)