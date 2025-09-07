import math
x = 2.444
y = 0.869e-2
z = -0.13e3
d = abs(y - x)
s = ((x**(y+1) + math.tan(y - 1)) / (1 + x * abs(y - math.tan(z)))) * (1 + d) + d**2/2 - d**3/3
print(s)
