# message = "global"

# def outer():
#     message = "enclosing"

#     def inner():
#         message = "local"
#         print(message)

#     inner()

# outer()

# list = "hello"
# def outer():
#     list = "world"

#     def inner():
#      global 
#   print(list("hii"))

#     inner()
# outer()

# print(list)

# count = 0
# def counter_fun(count):
#     count = count+1
#     if (count==10):
#         return count
#     return counter_fun(count+1)
# print(counter_fun(1))

# def make_message():
#     message = "Hello"
#     print(message)

# make_message()

def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

counter = make_counter()
print(counter)
print(counter)
print(counter)