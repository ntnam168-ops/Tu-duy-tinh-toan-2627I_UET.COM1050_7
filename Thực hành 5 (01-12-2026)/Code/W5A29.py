a, b, c = map(int, input().split())
def f(a, b, c):
	return [max(a, b, c), min(a, b, c)]
print(f(a, b, c))