# 先建立一个文本文件，然后将文件中的内容读出，
# 将大写字母转换为小写字母，并重新写回文件。

with open("./tmp/text.txt", "w", encoding="utf-8") as f:
    f.write("AAAAAAbbbbb")

with open("./tmp/text.txt", "r", encoding="utf-8") as f:
    s = f.read()

s = s.lower()

with open("./tmp/text.txt", "w", encoding="utf-8") as f:
    f.write(s)

print(s)
