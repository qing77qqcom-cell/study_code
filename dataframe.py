import pandas as pd

data = {
    "name": ["张三", "李四", "王五"],
    "age": [20, 21, 22],
    "score": [85, 90, 78]
}

df = pd.DataFrame(data)
print(df)
