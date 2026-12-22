# student={"name":"Ashok","age":21,"course":"python"}
# print(student)

# print(student["age"])

# student["city"]="mumbai"
# print(student)

# del student["city"]
# print(student)

# age=student.pop("age")
# print("removed",age)
# print(student)


# for key in student:
#     print(key)
    
# for value in student.values():
#     print(value)
    
# for key,value in student.items():
#     print(f"{key},{value}")
    


# for key, value in student.items():
#     print("Key:", key)
#     print("Value:", value)
    
# if "name" in student:
#     print("name exist in dictionary")

# print(student.get("age","age is not found"))


# student_extra={"grade":"A","year":2026}
# student.update(student_extra)

student= {
    "101":{"name":"ashok","age":21,"course":"python"},
    "102":{"name":"dipak","age":21,"course":"java"},
    "103":{"name":"krishna","age":21,"course":"c++"}
}
print(student)

for key,value in student.items():
    print(key,value)
    
for key, value in student.items():
    print("ID:", key)

    for k, v in value.items():
        print(f"{k} : {v}")

    print()
    
    print(list(student.keys()))
    print(list(student.values()))