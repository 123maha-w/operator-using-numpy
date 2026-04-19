import numpy as np
data_type = [('num','S15'),('OddEven',int),('height',float)]
OddEven = [('1'),('3'),('5'),('7'),('9'),('2'),('4'),('6'),('8'),('10')]

numbers = np.array(OddEven ,dtype=data_type)
print("sort by odd or even order")
print(numbers)
print("orginal ")
print(np.sort(numbers,order='height'))