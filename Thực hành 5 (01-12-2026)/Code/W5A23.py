def quadratic_roots_count(a, b, c):
	delta = b ** 2 - 4 * a * c
	if delta < 0:
		return 0
	if delta == 0:
		return 1
	return 2
a, b, c = map(int, input().split())
print(quadratic_roots_count(a, b, c))