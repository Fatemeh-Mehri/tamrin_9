dars_list = [{"name" : "math" , "unit" : 3 , "teacher" : "alavi" }
             ,{"name" : "geo" , "unit" : 2 , "teacher" : "rezaee" }
             ,{"name" : "phisic" , "unit" : 4 , "teacher" : "hosseini" }
             ,{"name" : "hist" , "unit" : 3 , "teacher" : "hosseini" }
             ,{"name" : "math" , "unit" : 2 , "teacher" : "mohammadi" }
             ,{"name" : "hist" , "unit" : 4 , "teacher" : "rezaee" }
             ,{"name" : "art" , "unit" : 3 , "teacher" : "habibi" }
             ,{"name" : "math" , "unit" : 3 , "teacher" : "alavi" }]

def moratabsazi(techer):
    return techer["teacher"]



dars_list.sort(key=moratabsazi)
techer_list = list(dars_list["techer"].sort(key=moratabsazi))

print(dars_list)
print(techer_list)

def vahed(unit):
    return unit["unit"]


print(sum(map(vahed,dars_list)))

#print(result)

#techer_name = []
#for dars in dars_list:
#    if dars["techer"] == "alavi":
#         return False
#    else:
 #       techer_name.append(dars)
