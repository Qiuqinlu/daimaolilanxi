# -*- coding: utf-8 -*-
"""D23 校园网故障排查助手 · 最小原型（命令行版）
主流程：读 D17 FAQ → 用户输入故障 → 调智谱 AI → 输出编号步骤 → 存盘
"""
import os
import requests
import json

# 复用 D13 的 key（本机用，别传 GitHub）
API_KEY = os.environ.get("ZHIPU_API_KEY", "请填入你的智谱API_KEY")
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
HEADERS = {
    "Authorization": "Bearer " + API_KEY,
    "Content-Type": "application/json"
}
_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KB_PATH = os.path.join(_BASE, "data", "校园网故障知识库.txt")
OUT_PATH = os.path.join(_BASE, "D23_prototype_result.json")

# 1. 读知识库（D17 那 10 条 FAQ）
with open(KB_PATH, "r", encoding="utf-8") as f:
    faq = f.read()

# 2. 系统提示词：约束 AI 只按资料回答
system = (
    "你是江西现代职业技术学院的校园网故障排查助手。"
    "只能根据下面提供的资料回答，不要编造资料里没有的步骤或功能。"
    "输出 3-6 步编号步骤，每步一句话，让用户照着做。"
    "资料里没有的，直接回答『资料里没有，请联系网络管理员』。\n\n"
    "【资料开始】\n" + faq + "\n【资料结束】"
)

# 3. 用户输入故障现象
question = input("请输入你的故障现象（如：室友能上我上不了）：").strip()
if not question:
    question = "校园网连不上，室友能上我上不了"

# 4. 调 AI
payload = {
    "model": "glm-4-flash",
    "messages": [
        {"role": "system", "content": system},
        {"role": "user", "content": question}
    ]
}
resp = requests.post(URL, headers=HEADERS, json=payload, timeout=30)
data = resp.json()
answer = data["choices"][0]["message"]["content"]

# 5. 打印 + 存盘
print("\n=== 排查步骤 ===")
print(answer)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump({"question": question, "answer": answer}, f, ensure_ascii=False, indent=2)
print("\n已存：" + OUT_PATH)
