# # study
# student = {"name": "张三", "age": 20, "major": "软件工程"}
# print(student)
# # 方式一：直接创建
# student = {"name": "张三", "age": 20}

# # 方式二：使用 dict()
# student = dict(name="张三", age=20)

# # 方式三：创建空字典
# student = {}
# # 访问字典
# student = {"name": "张三", "age": 20}

# print(student["name"])
# print(student.get("age"))

# del student["age"]


# # student.get("age")=10
# # student.items()
# # sorted()
# # lambda a: x[1]

# s2 = set([1, 2, 3, 3, 4])这里是将列表转换为集合吗


# import datetime

# now = datetime.datetime.now()
# print(now)

# print(now.strftime("%Y-%m-%d"))
# print(now.strftime("%H:%M:%S"))

# 完成下列任务：
# 已知集合： set1={'1','2','3','4','5'}
# 1) 判断 3 是否在集合中;
# 2) 将“Python”字符串添加到集合中并输出;
# 3) 删除集合中的‘4’这个元素并输出;
# 4) 删除集合的所有元素（集合保留）。

set1 = {"1", "2", "3", "4", "5"}
print(set1)

if 3 in set1:
    print(3 in set1)

set1.add("python")
print(set1)

# 问题
print(set1.pop())


set1.remove("4")
print(set1)


set1.clear()
print(set1)
