import requests
#GET拿数据
url = "https://httpbin.org/get"
headers = {
    "User-Agent": "Mozilla/5.0",
    "Token": "xxxxxxx"
}
res = requests.get(url, headers=headers)
print(res.status_code)   # 状态码 200=成功
print(res.json())        # 接口返回的 JSON 转字典,字典类型
print(res.text)          # 原始文本，字符串类型

#伪装浏览器，带登录信息，通过服务器验证