# 3.编写一个比较两个文件内容是否相同的程序，
# 若相同，显示“compare ok”，否则显示“not equal”。

with open("./tmp/text1.txt", "w", encoding="utf-8") as f:
    f.write("AAAAAAbbbb")

with open("./tmp/text2.txt", "w", encoding="utf-8") as f:
    f.write("AAAAAAbbbc")

with open("./tmp/text1.txt", "r", encoding="utf-8") as f:
    f1_s = f.read()

with open("./tmp/text2.txt", "r", encoding="utf-8") as f:
    f2_s = f.read()

if f1_s == f2_s:
    print("compare ok")
else:
    print("not equal")
