import time

def countdown(number):
    time.sleep(1)
    if number <=0:
        print('Done!')
    else:
        print(number)
        countdown(number - 1)

countdown(5)