# x = 2
# print(isinstance(x, str))
# x = '*(&^^**))*&'
# print(type(x))
# x = "r 'm 'u "
# print(x)
# x = 'I\'m'
# print(x)
# x = "Arshan\n shiri"
# print(x)
# x = "D:\Document\\\"new"
# print(x)
# x = 'D:\Document\new\table'
# print(x)
# x = 'D:\Document\new\table'
# x = "D:" \
#     "\Document" \
#     "\\new\\table"
# print(x)
# x = """a
# r \n
# sh
# an
# """
# print(x)
# x = """\
# a
# r i
# sh
# an\
# """
# print(x)
# x = 'arshan '
# s = 'shiri'
# print('arshan' + 'shiri')
# print('arshan' + ' ' + 'shiri')
# print("arshan " * 3)
# print("arshan " * 3)
# print(4 * ("arshan " + "shiri"))
# print("arshan " "shir " "01")
# # از متغیرم می شه استفاده کرداما نه به روش بالا
# x += s
# print(x)
# print(x[-1])
# print(x[6: 12])
# print(x[-4: -2])
# print(x[: -2])
# print(x[: -2])
# print(x[1:])
# print(x[:])
# print(x[0: 2] + x[2:])
# print(x[-2:])
# print(x[0: 6: 2])
# print(x[:: 2])
# print(x[: 100000000000000])
# print(x[12: 12])
# print(len(x))
# print(x[len(x) - 1])
# print(x[:: -1])
# print(len(x))
# print(x[0: len(x)])
# s = x
# s = s.upper()
# s = s.lower()
# print(s.upper())
# print(s.lower())
# s = s.count('r')
# print(s)
# s = x
# print(s.count('ha'))
# print(s)
# # همه رو تو متغیر می شه سیو کرد پایینیا
# print(s.endswith("ati"))
# print(s.startswith('ars'))
# print(s.find("r"))
# print(s.rfind("r"))
s = 'raarar'
# print(s.find("r", 2))
# s = "rgکم9"
print(s.isalnum())
# s = "323"
print(s.isnumeric())
# s = '*'
# l = ["a", "w", "8"]
# f = ("a", "w", "8")
# print(s.join(l))
# print(s.join(f))
# s = "arshan shiri 01 pyton"
# print(s.split(" "))
# print(s.replace(' ', "+"))
# s = "  ++arshan+shiri  +++  "
# print(s.strip())
# s = "++arshan  shiri+++"
# print(s.strip('+'))
# print(s.lstrip('+'))
# print(s.rstrip('+'))
# s = "arshan shiri"
# print(s.capitalize())
# print("arshan"
#       "shiri")
# print("arshan\" shiri")
# print('arshan\' shiri')
# # Todo: ASCII
# # Todo: UNICODE
# print(ord("A"))
# print(chr(65))
# print("char: \u0489")
# print("char: \U00002DBB")
# print("char: \052")
# print("char: \x2a")
# print("char: \u000Areza")
# print("char: \x0areza")
# print("char: \nreza")
# print("char: \breza")
# print("char:\nreza\u0008")
# print("arshan\rshiri")
# print(r"char\r reza dolt\rreza")
# print(R"char\r reza dolt\rreza")
# x = 1.233
# y = 8
# print("x: ", round(x, 1), "\ny: ", y)
#! Strin format 1
# # %
# x = 2
# y = 3.6
# print("x is: %i\ny is: %i" % (x, y))
# print("x is: %i\ny is: %i" % (9, 8))
# print("x is: %i\ny is: %i\nz = %i" % (x, y, 5 + 2))
# TODO: [(key)] [flag] [w] [.p]type
# print("%i" % (2))
# print("%i" % (2.4332232))
# print("%c" % (56))
# print("%c" % ('x'))
# print("%c" % ('8'))
# print("ali: %s" % ("arshan"))
# print("ali: %s" % ("4"))
# ? %i == %d
# print("%o" % (359))
# print("%x" % (10))
# print("%X" % (10))
# print("%X" % (10443))
# print("%e" % (1044343334))
# print("%E" % (1044343334))
# print("%f" % (1.044_343_334))
# print("%f" % (2e+400))
# print("%F" % (2e+400))
# print("%r" % ("sss"))
# print("%.2f" % (100.66666666666666))
# print("%.8f" % (100.666_666_666_666_666))
# print("%25f" % (100.666_666_666_666_666))
# print("%25.2f" % (100.666_666_666_666_666))
# print("%+6.2f" % (1.666_666_666_666_666))
# print("%-6.2f" % (1.666_666_666_666_666), '*', sep="")
# print("%06.2f" % (1.666_666_666_666_666))
# print("%08.2f" % (1.666_666_666_666_666))
# d = {'a': 2, 'b': 7}
# c = 1.666_666_666_666_666
# print("%(a)f\n%(b)i" % (d))
# print("%(b)f\n%(a)i" % ({'a': 2, 'b': 7}))
# y = 3.465755665
# print("%8.*f"%(2, y))
# p = int(input("p: "))
# z = int(input("z: "))
# print("%*.*f"%(2, p, y))
# print("%*.*f"%(2, p, y))
#! String format 2
# x = 5
# y = 7.565535353
# print("x is {}\ny is {}\nz is {}".format(5, y, 5 + 7))
# print("x is {0}\ny is {1}\nz is {2}".format(5, y, 5 + 7))
# print("x is {2}\ny is {2}\nz is {2}".format(5, y, 5 + 7))
# print("x is {0}\ny is {1}\nz is {1}".format(5, y, 5 + 7))
# d = {'x': 5, 'y': 8, 'z': 2.366}
# print("x is {x}\ny is {y}\nz is {z}".format(**x))
# print("x is {y}\ny is {y}\nz is {z}".format(**x))
# print("x is {y}\ny is {y}\nz is {z}".format(x=d['x'], y=d['y'], z=d['z']))
# print("x is {1}\ny is {2}\nz is {0}".format(*"ars"))
# print("x is {1}\ny is {2}\nz is {0}".format(*[1, 2, 9]))
# ? "{" [field_name] ["!" conversion] [":" format_spec] "}"
# print("x is {0!s}".format("arshan"))
# print("x is {0!r}".format("arshan"))
# print("x is {0!a}".format("arshan"))
# ? [[fill]align][sign][#]{0}[width][grouping_option][.precision][type]]
# print("x is {0:.2}".format(1.192))
#! type({}) = types(%)
# print("x is {0:d}".format(110))  # type
# print("x is {0:f}".format(110))  # type
# print("x is {0:%}".format(1/3))  # type
# print("x is {0:.2f}".format(1.199))  # .precision
# print("x is {0:,.2f}".format(11056564))  # grouping_option
# print("x is {0:_.2f}".format(1109089898))  # grouping_option
# print("x is {0:8,.2f}".format(11))  # width
# print("x is {0:08,.2f}".format(11))  # 0
# print("x is {0:b}".format(3322))  # type
# print("x is {0:#b}".format(3322))  # [#]
# print("x is {0:+}".format(52))  # sign
# print("x is {0:-}".format(52))  # sign
# print("x is {0: }".format(52))  # sign
# print("x is {0:>15}".format(12), "*", sep='')  # align
# print("x is {0:<15}".format(12), "*", sep='')  # align
# print("x is {0:^15}".format(12), "*", sep='')  # align
# print("x is {0:*^15}".format(12), "*", sep='')  # fill
# print("x is {0:{align}15}".format(12, align='<'), '*', sep='')
# x = input("sign: ")
# print("x is {0:{align}{sign}15}"
# .format(12, sign='+', align='<'), '*', sep='')
# print("x is {0:{align}{sign}15}"
# .format(12, sign=x, align='<'), '*', sep='')
#? Type n = number
#! Strin format 3
# x = 5
# y = 2.3334
# z = "arshan"
# print(F"x is {x}")
# print(f"x is {x}")
# print(f"x is {x}\ny is {y}\nz is {5**2}")
# print(F"x is {z!s}")
# print(F"x is {y:.2f}")
# print("x is {x}")
# print(F"{{x}} is {x}")
# print(F"{{x}} is {{{x}}}")
# print(F"{{x}} is {{{{x}}}}")
# print("{{0}} is {{{1}}}".format(x, y))
# def f(s):
    # return s.upper()
# print(f"x is {f(z)}")
# print(f'x is {z.replace('a', "_")}')
# name = z
# age = 4.6353
# msg = (
#     f"name: {name}\n"
#     f"age: {age}"
# )
# print(msg)
# import datetime
# # print(datetime.datetime.now())
# # print(datetime.datetime.today())
# today = (datetime.datetime.today())
# print(today)
# print(f"today: {today:%Y}")
# print(f"today: {today:%Y/%m}")
# print(f"today: {today:%Y8**%b}")
# print(f"today: {today:%b/%Y}")
# print(f"today: {today:%Y/%b/%I}")
# print(f"today: {today:%b/%Y/%H}")
# print(f"today: {today:%b/%Y/%H/%M}")