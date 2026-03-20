import pandas as pd

# 你的原始数据（字典）
data = {
    "name": ["张三", "李四", "王五"],
    "age": [20, 21, 22],
    "score": [85, 90, 78]
}

# 必须先变成 pandas 表格（DataFrame），才能存文件
df = pd.DataFrame(data)

print("=== 原始表格 ===")
print(df)

# 存为 CSV
df.to_csv("data.csv", index=False, encoding="utf-8-sig")
# 从 CSV 读取
df_from_csv = pd.read_csv("data.csv")
print("\n=== 从 CSV 读回 ===")
print(df_from_csv)
#要安装openpyxl
# 存为 Excel
df.to_excel("data.xlsx", index=False)
# 从 Excel 读取
df_from_excel = pd.read_excel("data.xlsx")
print("\n=== 从 Excel 读回 ===")
print(df_from_excel)
print("\n=== 运行===")
print(df.head(4))
print("\n=== 运行===")
df.info()       # 字段信息
print("\n=== 运行===")
print(df.describe())