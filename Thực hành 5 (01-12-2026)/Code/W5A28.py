import math

def angle(A, B, C):
    BA = (A[0] - B[0], A[1] - B[1])
    BC = (C[0] - B[0], C[1] - B[1])
    dot = BA[0] * BC[0] + BA[1] * BC[1]
    len_BA = (BA[0] ** 2 + BA[1] ** 2) ** 0.5
    len_BC = (BC[0] ** 2 + BC[1] ** 2) ** 0.5
    cosB = dot / (len_BA * len_BC)
    return math.degrees(math.acos(cosB))
    
a = eval(input())
b = eval(input())
c = eval(input())
print(angle(a, b, c))