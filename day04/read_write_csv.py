#读写csv文件
import csv
from os import write
import csv
import random


with open("../resource/student.csv","w",encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(['姓名','年龄','性别'])
    writer.writerow(['李四',18,'男'])

with open("../resource/student.csv","r",encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

