# 从键盘上输入一行字符，
# 将其中的大写字母全部转换为小写字母，
# 然后输出到一个磁盘文件中保存。
s = input("s:")
s = s.lower()

with open("./tmp/text.txt", "w+", encoding="utf-8") as f:
    f.write(s)
    f.seek(0)
    print(f.read())
