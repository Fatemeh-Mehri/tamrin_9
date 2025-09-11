dars_list = [{"name": "math", "unit": 3, "teacher": "alavi"}
    , {"name": "geo", "unit": 2, "teacher": "rezaee"}
    , {"name": "phisic", "unit": 4, "teacher": "hosseini"}
    , {"name": "hist", "unit": 3, "teacher": "hosseini"}
    , {"name": "math", "unit": 2, "teacher": "mohammadi"}
    , {"name": "hist", "unit": 4, "teacher": "rezaee"}
    , {"name": "art", "unit": 3, "teacher": "habibi"}
    , {"name": "math", "unit": 3, "teacher": "alavi"}]


def moratabsazi(techer):
    return techer["teacher"]


result = sorted(dars_list, key=moratabsazi)
print(result)

new_result = list(map(moratabsazi, result))
print(new_result)

teacher_list = []
for teacher in result:
    if teacher["teacher"] not in teacher_list:
        teacher_list.append(teacher["teacher"])

for teacher in teacher_list:
    print(teacher)

print("Units Per Teacher:")
for teacher in teacher_list:
    total_units = 0
    for i in result:
        if i["teacher"] == teacher:
            total_units += i["unit"]
    print(f" \t\t\t\t{teacher} : {total_units}")

print("_" * 50)
