#函数
import functools
import operator
import random
import string


def f(m, n):
    temp = 1
    for num in range(m, n+1):
        temp *= num
    return temp

print(f(2, 4))

# 设计一个生成随机验证码的函数，验证码由数字和英文大小写字母构成，长度可以通过参数设置。

ALL_CHAR = string.digits + string.ascii_letters
def random_code(*,length = 4):
    return ''.join(random.choices(ALL_CHAR, k = length))

print(random_code())
print(random_code(length = 6))

# 高阶函数
# 函数可以作为函数的参数，函数也可以作为函数的返回值。把一个函数作为其他函数的参数或返回值的用法，我们通常称之为“高阶函数”。

# 自定义累加操作

def calc(init_value, op_func, data_list):
    result = init_value
    for item in data_list:
        result = op_func(result, item)
    return result

def add(x, y):
    return x + y
def multiply(x, y):
    return x * y
print(calc(0, add, [1, 2, 3, 4, 5]))
print(calc(1, multiply, [num for num in range(1,10)]))

# Lambda函数
old_nums = [35, 12, 8, 99, 60, 52]
new_nums = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, old_nums)))
print(new_nums)  # [144, 64, 3600, 2704]

num = lambda n: functools.reduce(operator.mul, range(2, n+1), 1)
print(num(5))

"""
偏函数是指固定函数的某些参数，生成一个新的函数，这样就无需在每次调用函数时都传递相同的参数。
在 Python 语言中，我们可以使用functools模块的partial函数来创建偏函数。
例如，int函数在默认情况下可以将字符串视为十进制整数进行类型转换，如果我们修修改它的base参数，
就可以定义出三个新函数，分别用于将二进制、八进制、十六进制字符串转换为整数，代码如下所示。
"""


int2 = functools.partial(int, base=2)
int8 = functools.partial(int, base=8)
int16 = functools.partial(int, base=16)

print(int('1001'))    # 1001

print(int2('1001'))   # 9
print(int8('1001'))   # 513
print(int16('1001'))  # 4097