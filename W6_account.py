import csv
import os
FILE="account.csv"
if os.path.exists(FILE):
  with open(FILE,"r",encoding="utf-8",newline="")as f:
    records=list(csv.reader(f))
else:
  records=[]
for r in records:
  print(r)
item=input("记一笔(例:鱼肉,25,午餐)直接回车退出:")
if item:
  records.append(item.split(","))
with open(FILE,"w",encoding="utf-8",newline="")as f:
  writer=csv.writer(f)
  writer.writerows(records)
print("已记账,下次打开还在。")
total=sum(float(r[1])for r in records if r)
print("总支出:",total)
print("吃饭类账目:")
for r in records:
  if r and r[0]=="吃饭":
    print(r)
