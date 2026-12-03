# -*- coding: utf-8 -*-
import requests
import json
import time

# 复用 D12 的 key（本机用，别传 GitHub）
API_KEY = "你的key填这里_从bigmodel.cn领_别传GitHub"
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
HEADERS = {
    "Authorization": "Bearer " + API_KEY,
    "Content-Type": "application/json"
}

# 要批量问的问题（自己改这里，想问什么改什么）
questions = [
    "用一句话解释什么是 IP 地址",
    "TCP 和 UDP 有什么区别？一句话说清",
    "用一句话解释什么是 AI 大模型",
    "CSMA/CD和MAC是什么？LAN它又是什么？它又可以采用哪些传输介质",
    "简述吉比特以太网与10吉比特以太网的应用领域",
]

results = []
for i, q in enumerate(questions, 1):
    payload = {
        "model": "glm-4-flash",
        "messages": [{"role": "user", "content": q}]
    }
    resp = requests.post(URL, headers=HEADERS, json=payload, timeout=30)
    data = resp.json()
    ans = data["choices"][0]["message"]["content"]
    print(f"[{i}] 问：{q}")
    print(f"    答：{ans}")
    results.append({"question": q, "answer": ans})
    time.sleep(0.5)  # 慢一点，防限流

# 一次性存盘：列表里每条都是一个问题+一个答案
with open(r"D:\ai练习\项目\output\D13_batch_result.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print(f"已存 {len(results)} 条到 D:\\ai练习\\项目\\output\\D13_batch_result.json")
