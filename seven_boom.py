# 7boom
def seven_boom(end_number):
    the_str_list = '0'
    for num in range(1,end_number):
        now_str = str(num)
        if now_str.count('7')>0:
            the_str_list = the_str_list + ',boom'
        else:
            the_str_list = the_str_list + ',' + now_str
    return the_str_list

x= int(input("welcome to seven boom choose end number: " ))
print(seven_boom(x))
