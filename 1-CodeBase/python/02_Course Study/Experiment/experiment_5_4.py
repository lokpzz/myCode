# 4.生成0-9的数值，
# 要求每一个数值乘以你的幸运数字（幸运数字由键盘输入），
# 最后将生成器对象转换成列表，
# 输出列表的结果（利用列表推导式完成）。
lucky_num = int(input("your luck number is "))
generator = (i * lucky_num for i in range(10))
result = list(generator)
print(result)
print([i * lucky_num for i in range(10)])
