import requests
#GET拿数据
url = "https://httpbin.org/get"
params = {"page": 1, "size": 10}
res = requests.get(url, params=params)
print(res.status_code)   # 状态码 200=成功
print(res.json())        # 接口返回的 JSON 转字典,字典类型
print(res.text)          # 原始文本，字符串类型

#带参数请求 = 在网址后面拼一串：?page=1&size=10
#用来告诉服务器：你要哪一页、要多少条、搜什么内容。
#request:网络请求，调用接口，爬虫