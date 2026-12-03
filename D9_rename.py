# D9 文件操作：批量重命名
# 只在这个测试文件夹里练，别拿桌面真实文件试
import os

folder = r"D:\ai练习\项目\output\D9测试"
os.makedirs(folder, exist_ok=True)   # 文件夹不存在就自动建

# 1. 造 5 个测试文件（第一次运行；已有 photo_ 文件就跳过）
photos = [f for f in os.listdir(folder) if f.startswith("photo_")]
if not photos:
    for i in range(1, 6):
        with open(os.path.join(folder, f"photo_{i}.txt"), "w", encoding="utf-8") as f:
            f.write("测试文件")
    photos = [f for f in os.listdir(folder) if f.startswith("photo_")]
    print("已造 5 个测试文件")

# 2. 批量重命名：photo_1.txt -> ql_01.txt
for n, old in enumerate(sorted(photos), 1):
    ext = os.path.splitext(old)[1]        # 取扩展名 .txt
    new = f"ql_{n:02d}{ext}"              # 02d = 两位序号：01 02 03...
    os.rename(os.path.join(folder, old), os.path.join(folder, new))
    print(old, "->", new)

print("D9 完成! 打开文件夹看结果")
