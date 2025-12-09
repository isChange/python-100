# 列表
import random

items1 = [35, 12, 99, 68, 55, 35, 87]
items2 = ['Python', 'Java', 'Go', 'Kotlin']
items3 = [100, 12.3, 'Python', True]
print(items1)  # [35, 12, 99, 68, 55, 35, 87]
print(items2)  # ['Python', 'Java', 'Go', 'Kotlin']
print(items3)  # [100, 12.3, 'Python', True]

items4 = list(range(1, 10))
items5 = list('hello')
print(items4)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(items5)  # ['h', 'e', 'l', 'l', 'o']
# 连接列表
# + 将多个列表连接起来
print(items1 + items4)
items2 += items5
print(items2)
# * 将列表重复指定次数
print(items4 * 2)
# in   not in 是否存在列表中
print(32 in items1)
print(32 not in items1)
# 索引访问元素
# 访问范围 正序 0 ~ size -1  倒序 -size ~ -1
print(items1[0])
print(items1[-1])

"""
如果希望一次性访问列表中的多个元素，我们可以使用切片运算。切片运算是形如[start:end:stride]的运算符，
其中start代表访问列表元素的起始位置，end代表访问列表元素的终止位置（终止位置的元素无法访问），而stride
则代表了跨度，简单的说就是位置的增量，比如我们访问的第一个元素在start位置，那么第二个元素就在
start + stride位置，当然start + stride要小于end。我们给上面的代码增加下面的语句，
来使用切片运算符访问列表元素。
"""

print(items1[0:len(items1):2])

# 添加元素
items1.append(100)
print(items1)
items1.insert(1, 200)
print(items1)

# 删除 remove pop  其中remove只能删除列表有的元素，pop可以删除列表最后一个元素，也可以指定删除位置的元素
if 200 in items1:
    items1.remove(200)
print(items1)
items1.pop()
print(items1)
items1.pop(2)
print(items1)
# 列表的index方法可以查找某个元素在列表中的索引位置，如果找不到指定的元素，
# index方法会引发ValueError错误；列表的count方法可以统计一个元素在列表中出现的次数，代码如下所示
items = ['Python', 'Java', 'Java', 'C++', 'Kotlin', 'Python']
print(items.index('Python'))     # 0
# 从索引位置1开始查找'Python'
print(items.index('Python', 1))  # 5
print(items.count('Python'))     # 2
print(items.count('Kotlin'))     # 1
print(items.count('Swfit'))      # 0
# 从索引位置3开始查找'Java'
# print(items.index('Java', 3))    # ValueError: 'Java' is not in list

# 列表的sort操作可以实现列表元素的排序，而reverse操作可以实现元素的反转
items = ['Python', 'Java', 'C++', 'Kotlin', 'Swift']
items.sort()
print(items)  # ['C++', 'Java', 'Kotlin', 'Python', 'Swift']
items.reverse()
print(items)  # ['Swift', 'Python', 'Kotlin', 'Java', 'C++']
# 列表生成式

items = []
for i in range(1, 100):
    if i % 3 == 0 or i % 5 == 0:
        items.append(i)
print(items)
# 将面上的循环改为列表生成式
items = [i for i in range(1, 100) if i % 3 == 0 or i % 5 == 0]
print(items)

# 多维列表
scores = [[95, 83, 92], [80, 75, 82], [92, 97, 90], [80, 78, 69], [65, 66, 89]]
print(scores[0])
print(scores[0][1])

# 双色球

redBall = [i for i in range(1, 34)]
blueBall = [i for i in range(1, 17)]

cBall = random.sample(redBall, 6)
cBall.append(random.choice(blueBall))
print(cBall)

