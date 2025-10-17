# def say_hello(name):
#     return f"Hello {name}"
#
# def say_bye(name):
#     return f"Bye, {name}"
#
# def speak(func):
#     return func("arshan")
#
# print(speak(say_hello))
# print(speak(say_bye))
#-------------------------------------------
# def parent(num):
#     print("do something in parent")
#
#     def first_children():
#         print("do something in first children")
#
#     def second_children():
#         print("do something in child")
#
#     if num == 1:
#         return  first_children
#
#     else:
#         return second_children
#
#     first_children()
#     second_children()
#
# first = parent(1)
# second = parent(2)
# parent(1)
# print('-'*100)
# print(first)
# print(first())
# _ first_child
from itertools import repeat

#-----------------------------------------
# import functools
# #
# #
# def my_decorator(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         print("do something 1")
#         func(*args, **kwargs)
#         print("do something 2")
#
#     return wrapper
#
#
# #
# #
# def do_twice(func):
#     def wrapper():
#         func()
#         func()
#         return wrapper()
#
#
# #
# @my_decorator
# def say_hello(name):
#     print(f"hello {name}")
#
#
# #
# #
# @do_twice
# def say_bye():
#     print("by")



#
# say_hello(' arshan')

# print(help(print))
# print(say_hello.__name__)


#------------------------------------------------
# def percents(func):
#     def inner(*args,**kwargs):
#         print("%" *30)
#         func(*args,**kwargs)
#         print("%" *30)
# def star(func):
#     def inner(*args,**kwargs):
#         print("*" *30)
#         func(*args,**kwargs)
#         print("*" *30)
#     return inner
# @percents
# def printer(msg):
#     print(msg)
# printer("hello rocket")
#------------------------------------
# def repeat(num_times):
#     def decorator_repeat(func):
#         def wrapper(*args,**kwargs):
#             for _ in range(num_times):
#                 value = func(*args,**kwargs)
#             return  value
#         return wrapper
#     return decorator_repeat
#
# @repeat(3)
# def printer(msg):
#     print(msg)
#
# printer("hello rocket")


