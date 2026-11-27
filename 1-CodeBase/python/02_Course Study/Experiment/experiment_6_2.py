# 2.假设你有一个字典，它表示了某个班级里学生的姓名和他们对应的分数。要求：
# （1）初始化字典：创建一个名为student_scores的字典，
# 其中包含5名学生的姓名和分数，
# 例如：'Alice': 90, 'Bob': 85, 'Charlie': 92, 'David': 78, 'Eva': 88。
student_scores = {"Alice": 90, "Bob": 85, "Charlie": 92, "David": 78, "Eva": 88}

# （2）添加新学生：向student_scores字典中添加一个新学生的姓名和分数
# （例如：'Frank': 95）。
student_scores["Frank"] = 95

# （3）更新学生分数：将Bob的分数更新为90。
student_scores["Bob"] = 90

# （4）删除学生：从student_scores字典中删除David的条目。
del student_scores["David"]
# student_scores.pop('David')

# （5）查找学生分数：返回该学生的分数
print(student_scores["Alice"])
print(student_scores.get("Alice"))

# （6）获取最高分：返回最高的分数的学生姓名。
result = sorted(student_scores.items(), key=lambda a: a[1])
print(result[-1][0])

max_student = max(student_scores, key=student_scores.get)
print(max_student)
# （7）输出学生分数列表：将student_scores字典转换为一个列表，
# 列表中的每个元素都是一个元组，
# 包含学生的姓名和分数，并打印这个列表。
lis = list(student_scores.items())
print(lis)
