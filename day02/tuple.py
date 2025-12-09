# 元组
import timeit

a = (1, 2, 3)
print(a)
print(type(a))

# 当只有一个元素的时候 需要一个逗号隔开

print((1,))
print(type((1,))) #<class 'tuple'>
print(type((1))) #class 'int'>
# 打包 解包
b = 1,2,3
print(b)
print(type(b))

i, j, k = b
print(i, j, k)

# 解包异常
a = 1, 10, 100, 1000
# i, j, k = a             # ValueError: too many values to unpack (expected 3)
# i, j, k, l, m, n = a    # ValueError: not enough values to unpack (expected 6, got 4)

# 处理解包异常 使用*代替接受多个值，例如*k = [100,1000]
i, j, *k = a
print(i, j, k)

# 交换变量的值
a = 1
b = 2
c = 3

a, b = b, a
print(a, b)

a, b, c = b, c, a
print(a, b, c)

#
print(timeit.timeit('[0]*10',number=1000000))
print(timeit.timeit('(0)*10',number=1000000))