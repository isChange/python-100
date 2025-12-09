#序列化
import json

import requests

"""
json模块有四个比较重要的函数，分别是：

dump - 将Python对象按照JSON格式序列化到文件中
dumps - 将Python对象处理成JSON格式的字符串
load - 将文件中的JSON数据反序列化成对象
loads - 将字符串的内容反序列化成Python对象
"""
student = {
    "name": "张三",
    "age": 18,
    "scores": [90, 80, 100]
}
with open("../resource/student.json", "w", encoding="utf-8") as f:
    json.dump(student, f)
json_str = json.dumps(student, ensure_ascii=False)
print(json_str)

with open("../resource/student.json", "r", encoding="utf-8") as f:
    print(json.load(f))

print(type(json.loads(json_str)))
print(json.loads(json_str))


url_str = 'http://apis.juhe.cn/fapig/douyin/billboard'
api_key = 'JHd62029c990cd76ce8f6d233dc9ab548e+v8npGqqEjgI97H9VF/k7qoKjp+CMi+kWq7xUpPyXzwSXaHKuNZKD0Al+3va9QUvbswwYefNYoPk2G3whR+DrxCceBdKOkhhakOL5NN64LP86TemJCnyec0g2Nmp0YFlW1B+xZgsxEDs8ikW2RVSBWf6oAnfXSSj5TzOjkdwXbUhpobOELG3XW3KcDRYp9BSSFjG9zV7TxyumvjjZMJ1QsOnQbEuKlsTC6jdVTqWlFrkQY6/nO5+0+IN8DEhnXypPQLL/XS63GzuVlNJyjtEHjaJ1dvJc+KinPXPTTRd+x1dXyykJLY8iT69aUwID7RcTdHEoR65lUdm8cyQGqOE5mRkE4FZkad61aaKChy5dQeYqGOKM8Z61AVpqG1yvX31YCcKyZC/Fq2OQHbB3npHTSFC2XpxYWWZbsIa4l24iscpRl3gGbE7Dnmwp5XAgMBAAE='

requestParams = {
    "key": api_key,
    "type": "hot_video",
    "size": 10
}

resp = requests.get(url_str, params=requestParams)

if resp.status_code == 200:
    print(resp.json())
else:
    print(resp.status_code)

