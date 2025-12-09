# 装饰器
import time
from functools import wraps


# 记录执行时间和输入输出的装饰器
def func_log(func):
    def wrapper(*args, **kwargs):
        print(f'{func.__name__} start')
        print(f'{func.__name__} args: {args}, {kwargs}')
        result = func(*args, **kwargs)
        print(f'{func.__name__} end')
        print(f'{func.__name__} result: {result}')
        return result

    return wrapper


@func_log
def add(a, b):
    return a + b


print(add(1, 2))


# 可在wrapper上添加@wraps(func) 来保留func的元信息，在调用时可以不执行增强的部分
def func_log2(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f'{func.__name__} start')
        print(f'{func.__name__} args: {args}, {kwargs}')
        result = func(*args, **kwargs)
        print(f'{func.__name__} end')
        print(f'{func.__name__} result: {result}')
        return result

    return wrapper


@func_log2
def add2(a, b):
    return a + b


add2(1, 2)

add2.__wrapped__(1, 2)

def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)
s = time.time()
print(fib(51))
print(time.time() - s)