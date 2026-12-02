def are_collinear(x1, y1, x2, y2, x3, y3):
	return (x1 - x2) * (y3 - y2) == (y1 - y2) * (x3 - x2)

x1, y1, x2, y2, x3, y3 = map(int, input().split())
print(are_collinear(x1, y1, x2, y2, x3, y3))