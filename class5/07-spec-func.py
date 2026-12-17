# map, filter, reduce, zip

# nums = [1,2,3]

# def sq(x):
#     return x * x

# get_sqrt = list(map(sq, nums))

# print(get_sqrt)


# ##################

# new_nums = ["1", "2", "3"]

# #int(new_nums) # error 

# # for i in range(len(new_nums)): # 3
# #     new_nums[i] = int(new_nums[i])

# # print(type(new_nums[0]))

# convert_to_integer = list(map(int, new_nums))

# print(type(convert_to_integer[0]))



# # FILTER

# nums = [34, 54, 8, 2, 1, 3]
# get_filter_values = list(filter(lambda x: x > 5, nums))

# print(get_filter_values)


# # reduce
# from functools import reduce
# lis = ["Python", "Parhna", "Asan", "hai"]
# # 1. acc = Python, x = Parhna ==> acc + x ====> Python Parhna
# # 2. acc = Python Parhna, x = Asaan ======> Python Parhna Asan
# # 3. acc = Python Parhna Asaan + x = Hai ========> Python Parhna Asan Hai

# get_red = reduce(lambda acc, x: acc + " " + x, lis)
# get_red = reduce(lambda acc, x: acc + " " + x, lis)

# print(get_red)


# nums = [1,2,3,4,5,6]

# get_red2 = reduce(lambda acc, x: acc + x, nums)

# print(get_red2)



# Zip

lis1 = [1,2,3]
lis2 = [4,5,6]

result = list(zip(lis1, lis2))
print(result)

#paired = 

a,b = list(zip(*result))
print(a,b)