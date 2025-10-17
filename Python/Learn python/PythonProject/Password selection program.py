
# nums = []
# for num in range(10):
#     if num % 2 == 0:
#         nums.append(num)
# print(nums)
#---------------------------------------
# nums = [num for num in range(10) if num % 2 == 0]
# print(nums)
#---------------------------------------------------
import string , random
while True:
    length = int(input("Please enter your password length : "))
    char = string.ascii_letters + string.digits + "*@!"

    password = '.'.join([random.choice(char) for i in range(length)])

    print(f'your password : {password}')

    while True:
        answer = input("do you want another password (Y/N)? ").lower()
        if answer == 'n' or answer == 'y':
            break
    if answer == 'n':
        break