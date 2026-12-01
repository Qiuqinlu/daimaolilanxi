text=input("请贴一段英文进来:")
text=text.lower()                            #注意是将这段贴进来的英文按统一规格小写 但不是必须的 
text=text.replace(","," ")
text=text.replace("."," ")                    #replace的用法在这里是把逗号和点替换成空格
words=text.split()                            #这个是根据空格分割字符
counts={}
for w in words:                              #这里必须是words 只有这样才能得到各组字符单词
  if w in counts:
    counts[w]=counts[w]+1                    #字典counts赋值一定要写成counts[w]
  else:
    counts[w]=1
sorted_list=sorted(counts.items(),key=lambda x:x[1],reverse=True)            #不同函数之间要用逗号隔开  x:x[1]表示按数字从小到大排序打印出来 如果是x:x[0]的话是按照字母从小到大排序打印出来  reverse=True表示从相反的方向开始排 这里也就是把从小到大变成从大到小
print("频次前三:")
for words,num in sorted_list[:3]:
  print(woeds,num)



commit message
