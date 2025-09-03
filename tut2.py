# def greet(name1, name2):
#     print("Hello " + name1 + " and " + name2)
# greet("John", "Doe")

# def sum(*args):
#     print(args)
# sum(1,2,"Hari")


# def call_name(*args):
#     for name in args:
#         print("Hello", name)
# call_name("Ram", "shayam", "hari")

# def greet(*args, **kwargs):


# my_dic ={
#     "name" :"john"
# }
# # print(my_dic["name"])
# def greet(*names, **options):
#     '''args:
#     *name: name of student
#     **options("title": designation of people) '''
#     print("Name of", options['name'])
#     for name in names:
#        print("Hello", name)
# greet("Ram", "Hari", "Shyam", title = "Students", name ="ram")
#    print(options.get('title', names))

# def greet():
def masky(cc):
    numbers = str(cc)
    return print('#'*(len(numbers) - 4) + numbers[-4:])
masky(12345678333)