import os                              #先定一个系统

FILE="todo.txt"                      #定义一个文件

if os.path.exists(FILE):              #判断文件是否存在
  with open(FILR,"r",encoding="utf-8") as f:                 打开并读出文件中的类容
    todos=f.read().splitlines()                将类容读出并分裂排成一行行   读出文件主要是换行去除口格
else:
  todos=[]

print("===我的待办===")                    #这里用到for循环将文件类容全部打印
for t in todos:
  print(t)

new=input("请输入新待办(回车直接退出）：”）              #这里是添加新待办
if new:
  todos.append(new)                  #这里用if循环将新增待办添加到列表末尾

with open(FILE,"w",encoding="utf-8") as f:              #w是覆盖原文件 简单来说就是添加完了写回文件保存  为下一步打印做准备
  for t in todos:
    f.write(t+"\n")                    #这里用for先递进一遍  每一条后面加换行，存成一行

print("已保存,下次打开还在.")


  #这里补充 with open是安全打开文件 并自动退出 文件不容易被破坏 如果是open的话 你还要用close跑 必须直接写 中间错了就报错 
    还有r是只读不写   w是写入删除原来的 直接覆盖    append是添加到末尾    r+是可读可写
                encoding="utf-8"（中文不乱码）  FILE = "todo.txt" 把文件名存成变量
