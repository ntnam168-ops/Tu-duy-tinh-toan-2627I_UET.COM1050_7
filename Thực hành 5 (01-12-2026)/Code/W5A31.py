n = int(input())
def f(n):
	res = 0
	for i in range(1, n + 1):
		res += i * i
	return res
print(f(n))