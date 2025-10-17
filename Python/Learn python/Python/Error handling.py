

#= def Sum(a,b):
#=    assert(type(a) is int and type(b) is int),"numbers must be int"
#=    assert (a>=0 and b>=0),"argument must be bigger than zero"
#=    return a+b
#--------------------------------------------------------------------
# try:
#     print(Sum(1,-2))
# except AssertionError as error:
#     print("AssertionError: ",error)
# except:
#     print('something go wrong')
# else:
#-------------------------------------------------------------------

try:
    x=10
    if x>5:
        raise  Exception('something go wrong')
except Exception as error:
    print('error: ',error)

#----------------------------------------------------------
# try:
#     fo = open('file.txt','r')
# except FileNotFoundError as fnf_error:
#     print(fnf_error)
# except IOError :
#     print("error cant read file")
# except Exception as error:
#     print(error)
# else:
#     print("ok")
#     fo.close()



