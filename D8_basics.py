3# D8 Python 语法基础：变量 / 循环 / 函数
# 运行：python "D:\ai练习\项目\src\D8_basics.py"

# ---------- 1. 变量 ----------
name = "邱勤路"
age = 18
score = 88.5
is_student = True

print("姓名:", name)
print("年龄:", age)
print("成绩:", score)
print("是学生:", is_student)

# ---------- 2. 简单运算 ----------
next_age = age + 1
half_score = score / 2
print("明年年龄:", next_age)
print("成绩一半:", half_score)

# ---------- 3. for 循环 ----------
for i in range(1, 4):
    print("第", i, "次循环")

# ---------- 4. while 循环 ----------
count = 3
while count > 0:
    print("倒计时:", count)
    count = count - 1

# ---------- 5. 函数 ----------
def greet(who):
    print("你好,", who)

def add(a, b):
    return a + b

greet(name)
greet("AI训练营")
print("10+20 =", add(10, 20))
print("88+12 =", add(88, 12))

# ---------- 6. 列表 + 判断 ----------
scores = [88, 92, 75, 60, 45]
for s in scores:
    if s >= 90:
        print(s, "优秀")
    elif s >= 60:
        print(s, "及格")
    else:
        print(s, "不及格")

print("D8 我改过了!")
            