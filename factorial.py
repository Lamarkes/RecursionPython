def factorial(num):
    if num <= 1:
        return 1
    else:
        return num * factorial(num - 1)


x = factorial(5)
print(x)

# factorial 5
# 5 * factorial(5-1) ->4 (5*24=120)
# factorial 4 -> 4 * factorial(4-1) ->3(4*6=24)
# factorial 3 -> 3 * factorial(3-1) -> 2(3*2=6)
# factorial 2 -> 2 * factorial(2-1) -> 1 (2*1=2)
#factorial 1 -> factorial(1 -1) ->1