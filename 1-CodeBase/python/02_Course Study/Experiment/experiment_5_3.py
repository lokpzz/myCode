# 3.输入一个字符串，去掉字符串中的空格。例如：输入“aa ab ac dd”,输出“aaabacdd”


s = input("s:")
# s = s.replace(" ", "")
# print(s)

ans_s = s.split(" ")
ans_s = "".join(ans_s)
print(ans_s)
