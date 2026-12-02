def tongcs(n):
	res = 0
	while n:
		res += n % 10
		n //= 10
	return res
n = int(input())
while n > 9:
	n = tongcs(n)
if n == 1:
	print(True)
else:
	print(False)