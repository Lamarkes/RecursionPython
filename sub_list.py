

def sub_list(list):

    if len(list) == 0:
        return 0

    else:
        return list[0] - sub_list(list[1:])



my_list = [5,2]

sub = sub_list(my_list)
print(sub)