# 使用 randint()函数产生有5个数字（数字范围1-10）的数值列表 lis1，要求：
# （1）求 lis1 的元素个数
# （2）求 lis1 的平均值
# （3）返回随机打乱后的列表

import random

lis1 = [random.randint(1, 10) for i in range(5)]

print(len(lis1))
avg = sum(lis1) / len(lis1)
print(avg)

print(lis1)
for i in range(len(lis1)):
    tmp = random.randint(0, len(lis1) - 1)
    lis1[i], lis1[tmp] = lis1[tmp], lis1[i]

print(lis1)

random.shuffle(lis1)
print(lis1)
