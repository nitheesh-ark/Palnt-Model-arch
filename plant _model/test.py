import numpy as np

arr_1 = np.array([1,5,4])
arr_2 = np.array([2,8,0])

print(np.sum(arr_1))
total = arr_1 + arr_2
print(np.sum(total))
norm = total / 20
print("normalization scale down values ::: ", norm)
print(np.sum(norm))
print()


np.random.seed(123)
weigths = np.random.rand(3,3)
print(weigths)
total_sum_weigth = np.sum(weigths, axis=0)
print("row wise sumation",total_sum_weigth)

normalize_arr = total_sum_weigth/3
print(normalize_arr)
print(np.argmax(normalize_arr)) ## this line leads to predict next node 


a = ["hi how are you bro "]
print("length of single array  :::", len(a))