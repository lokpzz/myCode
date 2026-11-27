# 3.从键盘输入10个整数存入序列p中，
# 其中凡相同的数在p中只存入第一次出现的数，
# 其余的都被剔除。

# lis = []
# for i in range(10):
#     num = int(input(f"请输入第{i+1}个元素"))
#     if num not in lis:
#         lis.append(num)
# print(lis)


# lis = []
# for i in range(10):
#     num = int(input(f"请输入第{i+1}个元素"))
#     lis.append(num)
# res = list(set(lis))
# print(res)

set1 = set()
for i in range(10):
    num = int(input(f"请输入第{i+1}个元素"))
    set1.add(num)
lis = list(set1)
print(lis)
