# calculator2
result1 = 0
result2 = 0

def add1(num): # 계산기1
	global result1
	result1 += num
	return result1

def add2(num2): #계산기2
	global result2
	result2 += num2
	return result2
print(add1(3))
print(add1(4))
print(add2(3))
print(add2(7))

