# -*- coding: utf-8 -*-
"""D25 加界面：Streamlit 版校园网故障排查助手
   复用 D24 的检索逻辑 + D17 的 FAQ + 智谱 API
   启动：streamlit run D:/ai练习/项目/src/D25_app.py
"""
import os
import re
import requests
import streamlit as st

API_KEY = os.environ.get("ZHIPU_API_KEY", "请填入你的智谱API_KEY")
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
HEADERS = {
    "Authorization": "Bearer " + API_KEY,
    "Content-Type": "application/json"
}
_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KB_PATH = os.path.join(_BASE, "data", "校园网故障知识库.txt")

# ---- 1. 读知识库（与 D24 相同）----
@st.cache_data
def load_faq():
    with open(KB_PATH, "r", encoding="utf-8") as f:
        raw = f.read()
    blocks = re.split(r"【问题】", raw)[1:]
    faq = []
    for b in blocks:
        lines = [x.strip() for x in b.strip().split("\n") if x.strip()]
        if len(lines) >= 2:
            faq.append({"q": lines[0], "a": "\n".join(lines[1:])})
    return faq

faq_list = load_faq()

# ---- 2. 检索（与 D24 相同）----
def retrieve(question, top_k=3):
    def bigrams(s):
        s = re.sub(r"[^\u4e00-\u9fa5a-zA-Z0-9]", "", s)
        return [s[i:i + 2] for i in range(len(s) - 1)]
    grams = bigrams(question)
    scored = []
    for item in faq_list:
        text = item["q"] + item["a"]
        score = sum(text.count(g) for g in grams)
        scored.append((score, item))
    scored.sort(key=lambda x: -x[0])
    picked = [{"q": it["q"], "a": it["a"], "_score": s}
              for s, it in scored[:top_k] if s > 0]
    return picked if picked else [dict(faq_list[0], _score=0)]

# ---- 3. 页面 ----
st.set_page_config(page_title="校园网故障自助排查助手", page_icon="🌐")
st.title("校园网故障自助排查助手")
st.caption("江西现代职业技术学院 · 信息工程学院 · 30天训练营作品")

question = st.text_input(
    "说说你遇到的网络问题",
    placeholder="例如：室友能上我上不了、认证页面打不开、账号在线提示……"
)

if st.button("开始排查", type="primary"):
    if not question.strip():
        st.warning("先输入故障现象再点按钮")
    else:
        with st.spinner("正在检索资料并生成排查步骤……"):
            picked = retrieve(question)
            faq_text = "\n".join(f"【问题】{it['q']}\n{it['a']}" for it in picked)
            system = (
                "你是江西现代职业技术学院的校园网故障排查助手。"
                "只能根据下面提供的资料回答，不要编造资料里没有的步骤或功能。"
                "回答分两部分：先用一句话点明『问题大概出在校园网的哪一层』（终端/接入/认证/汇聚核心/出口），"
                "这部分只有资料里提到分层时才写，没有依据就不要硬猜。"
                "然后输出 3-6 步编号步骤，每步一句话，让用户照着做。"
                "资料里没有的，直接回答『资料里没有，请联系网络管理员』。\n\n"
                "【本次检索到的资料开始】\n" + faq_text + "\n【检索资料结束】"
            )
            try:
                resp = requests.post(URL, headers=HEADERS, json={
                    "model": "glm-4-flash",
                    "messages": [
                        {"role": "system", "content": system},
                        {"role": "user", "content": question}
                    ]
                }, timeout=30)
                answer = resp.json()["choices"][0]["message"]["content"]
            except Exception as e:
                st.error(f"调用失败：{e}")
                st.stop()

        st.subheader("排查步骤")
        st.markdown(answer)

        with st.expander("查看本次检索到的资料（评委爱看这个）"):
            for i, it in enumerate(picked, 1):
                st.markdown(f"**[{i}] {it['q']}**（命中 {it['_score']}）")
                st.text(it["a"])

st.divider()
st.caption(f"知识库：{len(faq_list)} 条校园网 FAQ · 检索后只喂最相关的 3 条给 AI")
