#You must increase your salary
Lu should be close to code
# daimailianxi

# 校园网故障自助排查助手

面向大学新生的校园网故障排查工具：输入故障现象，助手先定位问题出在网络哪一层（终端/接入/认证/汇聚核心/出口），再给出**依据本校网络资料**的编号排查步骤。通用 AI 不了解本校网络分层，本助手懂。

> 30 天编程与 AI 训练营第 4 周作品 · 江西现代职业技术学院 信息工程学院 计算机网络技术专业

## 功能

- **大模型集成**：智谱 GLM-4-Flash 生成排查步骤
- **RAG 检索增强**：从本校 12 条校园网 FAQ 中先检索最相关的 3 条再喂给 AI，而非全量灌入
- **五层网络定位**：回答前先点明故障发生在哪一层，无依据不硬猜
- **Web 界面**：Streamlit 实现，可展开查看本次检索到的资料

## 环境配置说明

- Python 3.10+（开发用 3.14）
- 依赖见 `requirements.txt`，安装：`pip install -r requirements.txt`
- 需要智谱 API Key（GLM-4-Flash 永久免费）：https://open.bigmodel.cn

**配置 Key（Windows PowerShell）**

```powershell
[Environment]::SetEnvironmentVariable("ZHIPU_API_KEY","你的key","User")
```

设完**必须新开终端**才生效。所有脚本通过 `os.environ.get("ZHIPU_API_KEY", ...)` 读取，仓库内不含任何真实 Key。

## 运行

```powershell
python src/D23_prototype.py          # 命令行原型
python src/D24_retrieval.py          # 检索增强版
streamlit run src/D25_app.py         # Web 界面（主作品）
```

浏览器打开 http://localhost:8501 ，输入「室友能上我上不了」即可看到分层定位与排查步骤。

## 目录结构

| 路径 | 说明 |
|---|---|
| `src/D15_prompt_test.py` | 提示词工程测试（五段式模板） |
| `src/D18_rss_ai.py` / `D19_model_compare.py` | RSS 摘要流水线 / 多模型对比评测 |
| `src/D23_prototype.py` | 最小可用原型 |
| `src/D24_retrieval.py` | RAG 检索增强版 |
| `src/D25_app.py` | Streamlit Web 界面（主作品） |
| `data/校园网故障知识库.txt` | 本校 12 条校园网 FAQ（含五层网络模型） |
| `data/D15_我的提示词.txt` | 可复用提示词模板 |
| `docs/作品展示_校园网助手.md` | 作品说明 |
| `docs/D28_大赛调研.md` | 参赛赛道与提交要求调研 |
| `screenshots/` | 界面截图 |

## 技术栈

Python · 智谱 GLM-4-Flash API · RAG（零依赖关键词检索）· Streamlit · Git

## 提交历史说明

本仓库完整保留了从环境搭建 → 每周 Python 练习 → 调用 API → AI 编排 → 作品成型的全过程，每个阶段独立提交，非一次性上传。

---

## 附：每周 Python 练习（成长轨迹）

| 周 | 文件 | 内容 | 学到 |
|---|---|---|---|
| W1 | W1_calc.py | 计算器 | 变量、input、if |
| W2 | W2_guess.py | 猜数字游戏 | while、break、random |
| W3 | W3_contacts.py | 通讯录 | 列表装字典、增删改查 |
| W4 | W4_wordcount.py | 词频统计（Top3） | split、字典计数、sorted+lambda 排序 |
| W5 | W5_todo.py | 待办清单（txt 读写） | os.path.exists、with open、r/w 模式、splitlines、编码 utf-8 |
| W6 |W6_account.py |csv记事本| csv读写/二维列表/newline
| D8-D13 | 根目录同名脚本 | API 调用 / 批量提问 | requests、JSON、文件操作 |

当前进度："M2 W2 进行中"(w1已完成)；AI 作品已完成，见上方。
