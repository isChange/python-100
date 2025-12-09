import random
# for

for i in range(10):
    print(i)

# 打印九九乘法表
for i in range(1, 10):
    for j in range(1,i + 1):
        print(j, "*", i, "=", i * j, end="\t")
    print()

# 求100以内的偶数和
sum = 0
for i in range(1,101):
    if i % 2 == 0:
        sum += i
print(sum)
# 步长为2
for i in range(1,10,2):
    print(i , end="\t")


# 猜数字
answer = random.randrange(1, 101)
counter = 0
while True:
    counter += 1
    num = int(input('请输入: '))
    if num < answer:
        print('大一点.')
    elif num > answer:
        print('小一点.')
    else:
        print('猜对了.')
        break
print(f'你一共猜了{counter}次.')