# D10 第一次调公开 API：把返回的 JSON 存成文件
import json
import requests

# 一个免费、无需 key 的公开测试接口
url = "https://jsonplaceholder.typicode.com/posts/1"

r = requests.get(url, timeout=15)   # timeout=15：最多等15秒，别一直卡着
print("状态码:", r.status_code)     # 200 = 成功

data = r.json()                     # 把返回的 JSON 转成 Python 字典
print("标题:", data["title"])
print("正文:", data["body"])

# 存到文件，ensure_ascii=False 让中文不变乱码，indent=2 缩进好看
out = r"D:\ai练习\项目\output\D10_api_result.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("已保存到:", out)
print("D10 完成!")
