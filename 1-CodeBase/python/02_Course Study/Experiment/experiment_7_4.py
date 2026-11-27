# 4.文件成绩分析综合.csv 中记录了学生实验课的成绩，
# 其中8次实验占总成绩的70%，
# 作业成绩占总成绩的30%，
# 请完成以下任务：
# 姓名,学号,实验一,实验二,实验三,实验四,实验五,实验六,实验七,实验八,作业成绩
# 叶灿,0121701100312,100,100,100,100,100,100,60,100,96
# 朱宇轩,0121701100702,100,100,100,100,100,100,90,100,99
# 陈一帆,0121701100730,100,100,100,100,50,100,80,75,89.25
# 王璐,0121701100733,100,100,100,100,100,100,100,100,100
# 张欣燕,0121701100736,100,100,100,100,100,100,90,75,95.25
# （1）计算每位同学的总成绩
# （2）在平时成绩后增加总成绩，
# 按总成绩降序排序，
# 总成绩相同时按学号降序排序，
# 写到文件“成绩分析汇总.csv”中

import csv

rows = []

with open("./tmp/student_grade.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames + ["总成绩"]

    for row in reader:
        experiment_total = 0

        homework_score = float(row["作业成绩"])

        for experiment in [
            "实验一",
            "实验二",
            "实验三",
            "实验四",
            "实验五",
            "实验六",
            "实验七",
            "实验八",
        ]:
            experiment_total += int(row[experiment])

        total_score = experiment_total / 8 * 0.7 + homework_score * 0.3

        print(f"{row['姓名']}总成绩：\t{total_score:.2f}")

        # 添加总成绩并保存记录
        row["总成绩"] = round(total_score, 2)
        rows.append(row)

# 按总成绩降序、学号降序排序
rows = sorted(rows, key=lambda x: (float(x["总成绩"]), x["学号"]), reverse=True)

# 写入新的 CSV 文件
with open("./tmp/成绩分析汇总.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("成绩分析汇总.csv 写入完成！")
