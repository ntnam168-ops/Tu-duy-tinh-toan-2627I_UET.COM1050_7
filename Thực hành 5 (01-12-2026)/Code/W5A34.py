n = int(input())
def v(n):
	s = str(n)
	for i in range(0, 10):
		if s.count(str(i)) > 1:
			return 0
	return n
def f(n):
	if n <= 0:
		return 0
	res = 0
	for i in range(1, n + 1):
		res += v(i)
	return res
print(f(n))