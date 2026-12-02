n, k = map(int, input().split())
def f(n, k):
	res = 1
	for i in range(1, n + 1):
		res *= i
	for i in range(1, k + 1):
		res //= i
	for i in range(1, n - k + 1):
		res //= i
	return res
print(f(n, k))