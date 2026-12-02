def distance(x, y):
	return (abs(x[0] - y[0]) ** 2 + abs(x[1] - y[1]) ** 2) ** 0.5 

def S(x, y, z):
	a = distance(x, y)
	b = distance(y, z)
	c = distance(z, x)
	p = (a + b + c) / 2
	return (p * (p - a) * (p - b) * (p - c)) ** 0.5
		
def point_in_quadrilateral(quad, p):
	a, b, c, d = quad
	s1 = S(a, b, c) + S(a, c, d)
	s2 = S(p, a, b) + S(p, b, c) + S(p, c, d) + S(p, d, a)
	return abs(s1 - s2) <= 1e-9
	
quad = eval(input())
p = eval(input())
print(point_in_quadrilateral(quad, p))