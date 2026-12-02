def f(n) -> bool:
	if n < 0:
		return False
	d = int(n ** 0.5)
	return d * d == n

n = int(input())
print(f(n))