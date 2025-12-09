# 发送短信
import json

import requests

api_key = 'e35a6d1afba8eba58767256c85e1c8a4'
resp = requests.post("http://sms-api.luosimao.com/v1/send.json",
    auth=("api", "key-" + api_key),
    data={
	"mobile": "18319855218",
	"message": "hello,wolrd【铁壳测试】"
    },timeout=3 , verify=False)
result =  json.loads( resp.content )
print(result)