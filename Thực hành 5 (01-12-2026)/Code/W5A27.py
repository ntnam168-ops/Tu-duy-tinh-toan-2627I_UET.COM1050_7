def f(l):
	res = 0
	for x in l:
		s = str(x)
		for k in s:
			res += k != '0'
	return res

l = list(map(int, input().split()))
print(f(l))