def is_one_product_of_others(a, b, c):
	return a * b * c == max(a, b, c) ** 2
a, b, c = map(int, input().split())
print(is_one_product_of_others(a, b, c))