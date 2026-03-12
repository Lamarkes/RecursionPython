

def sum_list(list):
    if len(list) == 0:
        return 0
    else:
        return list[0] + sum_list(list[1:])



my_list = [1,2,3,4,5]

sum =sum_list(my_list)

print(sum)