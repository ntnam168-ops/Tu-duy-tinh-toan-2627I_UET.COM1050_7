def detect_number_type(s):
	cnt = 0
	ok = False
	s = list(s)
	if s[0] == '-':
		del(s[0])
	for k in s:
		cnt += k.isdigit()
		if k == '.':
			ok = True
	if cnt == len(s):
		return 'int'
	if ok and s[0] != '.' and s[-1] != '.':
		return 'float'
	return 'neither'
s = input()
print(detect_number_type(s))