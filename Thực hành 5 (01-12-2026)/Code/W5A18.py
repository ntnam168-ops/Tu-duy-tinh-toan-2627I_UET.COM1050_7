n = int(input())
n = abs(n)
s = str(n)
if s == s[::-1]:
	print('yes')
else:
	print('no')