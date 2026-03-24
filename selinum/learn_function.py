# def greet(name):
#     print("Hello! Welcome to Python",name)
# greet('aman')

# def add(a,b):
#     return a + b
# result = add(5,6)
# print(result)

# def part3(name = 'admin'):
#     print("Hello",name)
# part3()
# part3("user")

# def part4(name , age):
#     print(f'Name:{name},AGE = {age}')

# part4(age=28, name='Aman')

# def part5(*num):
#     return sum(num)
# print(part5(1,2,3,4,5,6,7))

# def part6(**dumb):
#     for key , Value in dumb.items():
#         print(key , ":", Value)
# part6(name = "aman", age = 28, job ="QA")

#split_and_join = lambda x: "-".join(x.split(" "))
#print(split_and_join(input("enter a string\n")))

first_name = "aman kumar"
second_name = "12ASasm nmgir"

def UPP_first(first_name):
    if first_name[0].isalpha() and first_name[0].islower():
        return first_name.capitalize()
    return first_name
def solve(s):
    words = s.split()
    new_alpha = []
    for word in words:
        new_alpha.append(UPP_first(word))
    print(new_alpha)
    return " ".join(new_alpha)
print(solve(first_name))
