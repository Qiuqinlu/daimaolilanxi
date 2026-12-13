# -*- coding: utf-8 -*-
"""D18: RSS -> AI 摘要 -> 存盘（自动化流水线雏形）"""
import requests
import json
import os
import xml.etree.ElementTree as ET

os.makedirs(r"D:\ai练习\项目\output", exist_ok=True)

# ---------- 1. 抓 RSS ----------
RSS_URL = "https://www.solidot.org/index.rss"
items = []
try:
    r = requests.get(RSS_URL, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
    root = ET.fromstring(r.content)
    for it in root.findall(".//item")[:5]:
        title = it.findtext("title", "").strip()
        link = it.findtext("link", "").strip()
        if title:
            items.append({"title": title, "link": link})
    print("RSS 抓取成功，共", len(items), "条")
except Exception as e:
    # 网络不通也不卡住：用内置样例照样跑通整条流水线
    print("RSS 抓取失败，改用内置样例继续演示：", e)
    items = [
        {"title": "研究称每天走一万步并非必须，七千步即有显著健康收益", "link": ""},
        {"title": "国产大模型价格再降，API 调用成本进入分币时代", "link": ""},
        {"title": "我国科学家发布新一代量子计算原型机", "link": ""},
        {"title": "工信部：上半年新能源汽车产销量同比增长三成", "link": ""},
        {"title": "开源社区推出新工具，一行命令搞定多模型编排", "link": ""},
    ]

# ---------- 2. 拼成提示词 ----------
titles = "\n".join(f"{i+1}. {it['title']}" for i, it in enumerate(items))
prompt = f"你是科技新闻编辑。下面有 {len(items)} 条新闻标题，给每条写一句不超过20字的中文摘要，编号对应输出：\n{titles}"

# ---------- 3. 交给 AI ----------
API_KEY = os.environ.get("ZHIPU_API_KEY", "请填入你的智谱API_KEY")
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
payload = {"model": "glm-4-flash", "messages": [{"role": "user", "content": prompt}]}
headers = {"Authorization": "Bearer " + API_KEY, "Content-Type": "application/json"}

resp = requests.post(URL, headers=headers, json=payload, timeout=30)
print("状态码:", resp.status_code)
data = resp.json()
summary = data["choices"][0]["message"]["content"]
print("\n===== AI 摘要 =====")
print(summary)

# ---------- 4. 存盘（模拟"推送"产物，真推送以后接 server 酱一行 API）----------
result = {"来源": RSS_URL, "条数": len(items), "原始标题": items, "AI摘要": summary}
with open(r"D:\ai练习\项目\output\D18_rss_result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
with open(r"D:\ai练习\项目\output\D18_今日摘要.md", "w", encoding="utf-8") as f:
    f.write("# 今日科技摘要（RSS → AI 自动生成）\n\n" + summary + "\n")
print("\n已存：D18_rss_result.json 和 D18_今日摘要.md")
