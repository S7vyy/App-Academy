import time as t

while True:
    score = int(input("Enter your high score: "))
    record = 100
    if score > record:
        print("Congradulation! New Record!")
    else:
        print("Good Try! Keep playing hard!")

    t.sleep(1.5)
    proceed = input("Wanna continue?(Enter 'stop' to exit): ")
    if proceed == 'stop':
        print('Thanks for playing.')
        t.sleep(1.5)
        break
