def sum_halves(n):
	return int(n[:3]) + int(n[3:])
n = input()
print(sum_halves(n))