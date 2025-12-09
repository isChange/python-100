import math

print(321 + 12)  # 加法运算，输出333
print(321 - 12)  # 减法运算，输出309
print(321 * 12)  # 乘法运算，输出3852
print(321 / 12)  # 除法运算，输出26.75
print(321 // 12)  # 整除运算，输出26
print(321 % 12)  # 求模运算，输出9
print(321 ** 12)  # 求幂运算，输出1196906950228928915420617322241

a = 10
b = 3
a += b  # 相当于：a = a + b
a *= a + 2  # 相当于：a = a * (a + 2)
print(a)

# 海象运算符
print((a := 10))  # 10
print(a)  # 10

flag0 = 1 == 1
flag1 = 3 > 2
flag2 = 2 < 1
flag3 = flag1 and flag2
flag4 = flag1 or flag2
flag5 = not flag0
print('flag0 =', flag0)  # flag0 = True
print('flag1 =', flag1)  # flag1 = True
print('flag2 =', flag2)  # flag2 = False
print('flag3 =', flag3)  # flag3 = False
print('flag4 =', flag4)  # flag4 = True
print('flag5 =', flag5)  # flag5 = False
print(flag1 and not flag2)  # True
print(1 > 2 or 2 == 3)  # False

# 将华氏温度转换为摄氏温度

temp = float(input("请输入华氏度:"))

c = (temp - 32) / 1.8

print(f"华氏度{temp:.2f}")
print(f"摄氏度{c:.2f}")

# 计算圆周长和面积

temp = float(input("请输入半径:"))

d = temp * 2 * math.pi
e = temp **2 * math.pi

print("半径:", temp)
print("周长:", d)
print("面积:", e)

# 判断是否是闰年

temp = int(input("请输入年份:"))

isYes = temp % 4 == 0 and temp % 100 == 0
if isYes:
    print(temp, "是闰年")
else:
    print(temp, "非闰年")