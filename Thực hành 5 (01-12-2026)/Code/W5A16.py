def f(n) -> bool:
	s = str(n)
	res = 0
	for k in s:
		res += int(k) ** len(s)
	return res == n

n = int(input())
print(f(n))