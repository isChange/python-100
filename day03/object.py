# 面向对象
class Person:
    # 不允许动态加属性
    # __slots__ = ('name', 'age', 'sex')

    def __init__(self, name, age, sex):
        self.name = name
        self.age = age
        self.sex = sex
    def eat(self):
        print(f'{self.name} is eating')
    def sleep(self):
        print(f'{self.name} is sleeping -> 8h')
    def work(self):
        print(f'{self.name} is working')

class Student(Person):
    """
    继承父类
    """
    def __init__(self, name, age, sex, grade):
        super().__init__(name, age, sex)
        self.grade = grade
    def sleep(self):
        print(f'{self.name} is sleeping -> 9h')
    def work(self):
        print(f'{self.name} is studying')

class Teacher(Person):
    """
    继承父类
    """
    def __init__(self, name, age, sex, title):
        super().__init__(name, age, sex)
        self.title = title

    def sleep(self):
        print(f'{self.name} is sleeping -> 7h')

    def work(self):
        print(f'{self.name} is teaching')

teacher = Teacher('张三', 18, '男', '高级讲师')
teacher.work()
teacher.eat()
teacher.sleep()




#staticmethod装饰器声明了is_valid方法是Triangle类的静态方法，如果要声明类方法，可以使用classmethod装饰器
class Triangle(object):
    """三角形"""

    def __init__(self, a, b, c):
        """初始化方法"""
        self.a = a
        self.b = b
        self.c = c

    @staticmethod
    def is_valid(a, b, c):
        """判断三条边长能否构成三角形(静态方法)"""
        return a + b > c and b + c > a and a + c > b
    @classmethod
    def is_90(self , a, b, c):
        """判断是否是直角三角形(类方法)"""
        return a ** 2 + b ** 2 == c ** 2
    
    """
        property装饰器（Python 内置类型），这样三角形类的
        perimeter和area就变成了两个属性，不再通过调用方法的方式来访问，而是用对象访问属性的方式直接获得
    """
    @property
    def perimeter(self):
        """计算周长"""
        return self.a + self.b + self.c


    @property
    def area(self):
        """计算面积"""
        p = self.perimeter / 2
        return (p * (p - self.a) * (p - self.b) * (p - self.c)) ** 0.5


t = Triangle(3, 4, 5)
print(f'三角形是否合法: {Triangle.is_valid(3, 4, 5)}')
print(f'三角形是否是直角三角形: {Triangle.is_90(3, 4, 5)}')
print(f'周长: {t.perimeter}')
print(f'面积: {t.area}')
