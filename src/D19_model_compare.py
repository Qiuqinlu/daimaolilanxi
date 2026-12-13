# -*- coding: utf-8 -*-
"""D19: 同一任务交给不同模型，自己当裁判"""
import requests
import json
import os

os.makedirs(r"D:\ai练习\项目\output", exist_ok=True)

API_KEY = os.environ.get("ZHIPU_API_KEY", "请填入你的智谱API_KEY")
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
headers = {"Authorization": "Bearer " + API_KEY, "Content-Type": "application/json"}

TASK = "校园网连不上，室友能上我上不了。给出最多5步排查方法，大一学生能懂，不要命令行操作。"

models = ["glm-4-flash", "glm-4-air"]
results = {}
for model in models:
    print("\n正在问", model, "...")
    try:
        payload = {"model": model, "messages": [{"role": "user", "content": TASK}]}
        resp = requests.post(URL, headers=headers, json=payload, timeout=30)
        data = resp.json()
        if "choices" in data:
            answer = data["choices"][0]["message"]["content"]
            results[model] = answer
            print("[", model, "] 状态码", resp.status_code)
            print(answer)
        else:
            print("[", model, "] 失败:", data)
    except Exception as e:
        print("[", model, "] 出错:", e)

with open(r"D:\ai练习\项目\output\D19_compare_result.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print("\n已存 D19_compare_result.json")
