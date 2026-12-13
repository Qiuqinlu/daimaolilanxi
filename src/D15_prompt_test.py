# -*- coding: utf-8 -*-
import os
import requests
import json

# 复用 D12 的 key（本机用，别传 GitHub）
API_KEY = os.environ.get("ZHIPU_API_KEY", "请填入你的智谱API_KEY")
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
HEADERS = {
    "Authorization": "Bearer " + API_KEY,
    "Content-Type": "application/json"
}

# 读取提示词模板文件（D15_我的提示词.txt）
_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(_BASE, "data", "D15_我的提示词.txt"), "r", encoding="utf-8") as f:
    prompt = f.read()

# 把提示词连同"请用上面的要求回答"一起发给模型
payload = {
    "model": "glm-4-flash",
    "messages": [{"role": "user", "content": prompt}]
}
resp = requests.post(URL, headers=HEADERS, json=payload, timeout=30)
data = resp.json()
answer = data["choices"][0]["message"]["content"]

print("状态码:", resp.status_code)
print("AI回答:", answer)

# 存盘，方便对比
with open(r"D:\ai练习\项目\output\D15_prompt_result.json", "w", encoding="utf-8") as f:
    json.dump({"prompt": prompt, "answer": answer}, f, ensure_ascii=False, indent=2)
print("已存到 D:\\ai练习\\项目\\output\\D15_prompt_result.json")
