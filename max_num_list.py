
def max_num(list):
    if len(list) == 1:
        return list[0]
    else:
        max_rest = max_num(list[1:])
        return list[0] if list[0] > max_rest else max_rest


# 1, 3,


my_list = [5,3,1]

x = max_num(my_list)
print(x)