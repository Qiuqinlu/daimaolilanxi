# -*- coding: utf-8 -*-
"""D24 检索增强版：不再把 10 条 FAQ 全塞给 AI，
   而是先按关键词命中数挑出最相关的 3 条，只喂这 3 条。
   这就是 RAG（检索增强生成）的入门形态。"""
import os
import requests
import json
import re

# 复用 D13 的 key（本机用，别传 GitHub）
API_KEY = os.environ.get("ZHIPU_API_KEY", "请填入你的智谱API_KEY")
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
HEADERS = {
    "Authorization": "Bearer " + API_KEY,
    "Content-Type": "application/json"
}
_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KB_PATH = os.path.join(_BASE, "data", "校园网故障知识库.txt")
OUT_PATH = os.path.join(_BASE, "D24_retrieval_result.json")

# 1. 把知识库按【问题】切成一条条 FAQ
with open(KB_PATH, "r", encoding="utf-8") as f:
    raw = f.read()
blocks = re.split(r"【问题】", raw)[1:]       # 去掉开头非条目部分
faq_list = []
for b in blocks:
    lines = [x.strip() for x in b.strip().split("\n") if x.strip()]
    if len(lines) >= 2:
        faq_list.append({"q": lines[0], "a": "\n".join(lines[1:])})
print(f"知识库共 {len(faq_list)} 条 FAQ")

# 2. 零依赖检索：把问题切成两字片段，数每条 FAQ 命中多少
def bigrams(s):
    s = re.sub(r"[^\u4e00-\u9fa5a-zA-Z0-9]", "", s)
    return [s[i:i + 2] for i in range(len(s) - 1)]

def retrieve(question, top_k=3):
    grams = bigrams(question)
    scored = []
    for item in faq_list:
        text = item["q"] + item["a"]
        score = sum(text.count(g) for g in grams)
        scored.append((score, item))
    scored.sort(key=lambda x: -x[0])
    picked = []
    for s, item in scored[:top_k]:
        if s > 0:
            picked.append({"q": item["q"], "a": item["a"], "_score": s})
    return picked if picked else [dict(faq_list[0], _score=0)]   # 没命中就给第一条兜底

# 3. 用户输入
question = input("请输入你的故障现象（如：室友能上我上不了）：").strip()
if not question:
    question = "校园网连不上，室友能上我上不了"

picked = retrieve(question)
print(f"\n检索命中 {len(picked)} 条：")
for i, item in enumerate(picked, 1):
    print(f"  [{i}] {item['q']}  (命中 {item.get('_score', '?')})")

# 4. 只把命中的条目塞进提示词（这是与 D23 的核心区别）
faq_text = "\n".join(f"【问题】{it['q']}\n{it['a']}" for it in picked)
system = (
    "你是江西现代职业技术学院的校园网故障排查助手。"
    "只能根据下面提供的资料回答，不要编造资料里没有的步骤或功能。"
    "输出 3-6 步编号步骤，每步一句话，让用户照着做。"
    "资料里没有的，直接回答『资料里没有，请联系网络管理员』。\n\n"
    "【本次检索到的资料开始】\n" + faq_text + "\n【检索资料结束】"
)

# 5. 调 AI
payload = {
    "model": "glm-4-flash",
    "messages": [
        {"role": "system", "content": system},
        {"role": "user", "content": question}
    ]
}
resp = requests.post(URL, headers=HEADERS, json=payload, timeout=30)
answer = resp.json()["choices"][0]["message"]["content"]

print("\n=== 排查步骤 ===")
print(answer)

# 6. 存盘：多存一个 retrieved，证明"检索"真发生了
with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump({
        "question": question,
        "retrieved": [it["q"] for it in picked],
        "answer": answer
    }, f, ensure_ascii=False, indent=2)
print("\n已存：" + OUT_PATH)
