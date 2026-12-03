# -*- coding: utf-8 -*-
import requests
import json

# 1. 把你在 bigmodel.cn 领到的 API Key 粘到下面引号里
#    注意：key 等同密码，只在本机用，别传到 GitHub
API_KEY = "你的key填这里_从bigmodel.cn领_别传GitHub"

# 2. endpoint（门牌号）：智谱 OpenAI 兼容接口
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

# 3. 请求体（要问什么）
payload = {
    "model": "glm-4-flash",   # 永久免费模型
    "messages": [
        {"role": "user", "content": "用一句话向大一新生解释什么是计算机网络"}
    ]
}

# 4. 带上门禁卡（key）去敲门
headers = {
    "Authorization": "Bearer " + API_KEY,
    "Content-Type": "application/json"
}

resp = requests.post(URL, headers=headers, json=payload, timeout=30)
print("状态码:", resp.status_code)

data = resp.json()  # 把网上的 JSON 翻译成 Python 字典
answer = data["choices"][0]["message"]["content"]
print("AI回答:", answer)

# 5. 存盘（复用 D10 的 json.dump）
with open(r"D:\ai练习\项目\output\D12_glm_result.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("已存到 D:\\ai练习\\项目\\output\\D12_glm_result.json")
