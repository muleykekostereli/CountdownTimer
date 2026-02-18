import time

def countdown(t, step):
    while t > 0:
        mins, secs = divmod(t, 60)
        times_result = '{:02d}:{:02d}'.format(mins, secs)
        print(times_result)
        time.sleep(step)
        t = t - step
    print("end")
seconds = int(input("Enter the number of seconds: "))
step = int(input("How many steps: "))
countdown(seconds, step)