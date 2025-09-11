#لیست درس ها به همراه نام اساتید و واحد ها
dars_list = [{"name": "math", "unit": 3, "teacher": "alavi"}
    , {"name": "geo", "unit": 2, "teacher": "rezaee"}
    , {"name": "phisic", "unit": 4, "teacher": "hosseini"}
    , {"name": "hist", "unit": 3, "teacher": "hosseini"}
    , {"name": "math", "unit": 2, "teacher": "mohammadi"}
    , {"name": "hist", "unit": 4, "teacher": "rezaee"}
    , {"name": "art", "unit": 3, "teacher": "habibi"}
    , {"name": "math", "unit": 3, "teacher": "alavi"}]

#تابع مرتب سازی بر اساس نام استاد
def moratabsazi(techer):
    return techer["teacher"]

#لیست مرتب شده درس ها بر اساس نام اساتید به ترتیب حروف الفبا
result = sorted(dars_list, key=moratabsazi)
print(result)

#لیست نام اساتید به ترتیب الفبا
new_result = list(map(moratabsazi, result))
print(new_result)


#لیست نام اساتید بدون مقدار تکراری
teacher_list = []
for teacher in result:
    if teacher["teacher"] not in teacher_list:
        teacher_list.append(teacher["teacher"])

for teacher in teacher_list:
    print(teacher)

#چاپ نام اساتید به همراه تعداد واحد های هر یک
print("Units Per Teacher:")
for teacher in teacher_list:
    total_units = 0
    for i in result:
        if i["teacher"] == teacher:
            total_units += i["unit"]
    print(f" \t\t\t\t{teacher} : {total_units}")

print("_" * 50)
