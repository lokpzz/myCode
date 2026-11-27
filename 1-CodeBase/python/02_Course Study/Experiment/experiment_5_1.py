a = [10, 22, 38, 4, 5, 16, 7, 8, 2, 44, 15]
# 输出所有列表数据
print(a)
# 2表示起始坐标，10表示终止坐标，3表示步长，即每移动2个位置取值.
# for i in range(2, 10, 3):
#     print(a[i])
print(a[2:10:3])
b = a[2:10:3]
print(b)
b[0] = 10
print(b)
print(a)
# 排序列表并输出
tmp_a = a.copy()
tmp_a.sort()
print(tmp_a)
# 删除列表中第 3 个元素并输出
a.pop(2)

print(a)
