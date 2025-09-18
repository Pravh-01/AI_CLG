# dictionary was unordered before 3.7
d1 = { 
    'name' : 'Pravh',
    'age' : 21,
    'marks' : 7.5,
    ('monk') : 'no',
    # ['good'] : 'yes' # can't be done with a list
}

d1['good'] = 'true'

print(d1['good'])

# d1.update({"b": 5, "c": 3})

del d1['good']

# print(d1)
print(len(d1), "\n")
print(d1.keys(), "\n")
print(d1.values(), "\n")
print(d1.items(), "\n")

scores = {
    'alice' : 85,
    'bob' : 92,
    'charlie' : 88,
    'david' : 79,
    'eve' : 95,
}

print(scores.items())

def topper(marks):
    t_name = None
    t_score = 0

    for name, score in marks.items():
        if score > t_score : 
            t_name = name
            t_score = score

    return t_name, t_score

top_student, top_score = topper(scores)

print(top_student, "is a topper with ", top_score, "marks")

employees = {
    "emp1" : {'name': 'akaash', 'age' : 24, 'spd' : 850,},
    "emp2" : {'name': 'bhavesh', 'age' : 23, 'spd' : 920,},
    "emp3" : {'name': 'chetan', 'age' : 21, 'spd' : 880,},
    "emp4" : {'name': 'dhanush', 'age' : 20, 'spd' : 790,},
    "emp5" : {'name': 'allu', 'age' : 22, 'spd' : 950,}
}

top_emp = max(employees, key=lambda emp: employees[emp]['spd'])
print(top_emp, employees[top_emp] , "\n")
