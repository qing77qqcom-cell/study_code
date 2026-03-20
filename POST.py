import requests
url = "https://httpbin.org/post"
data = {"username": "zhangsan", "password": "123456"}

res = requests.post(url, json=data)
print(res.json())
#浏览器打开网址=GET，request.get()=GET,request.post()=POST
