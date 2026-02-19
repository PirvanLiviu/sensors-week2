from RPi import GPIO
import time

GPIO.setmode(GPIO.BCM)

led1 = 9
led2 = 10
led3 = 11
btn1 = 20
btn2 = 21

GPIO.setup(led1, GPIO.OUT)
GPIO.setup(led2, GPIO.OUT)
GPIO.setup(led3, GPIO.OUT)
GPIO.setup(btn1, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(btn2, GPIO.IN, pull_up_down=GPIO.PUD_UP)

try: 
    presses = 0
    last_state = GPIO.HIGH
    last_state2 = GPIO.HIGH
    while True:
        curr_state = GPIO.input(btn1)
        curr_state2 = GPIO.input(btn2)
        if presses == 1:
            GPIO.output(led1, True)
            GPIO.output(led2, False)
            GPIO.output(led3, False)
        elif presses == 2:
            GPIO.output(led1, False)
            GPIO.output(led2, True)
            GPIO.output(led3, False)
        elif presses == 3:
            GPIO.output(led1, False)
            GPIO.output(led2, False)
            GPIO.output(led3, True)
        elif presses == 4:
            GPIO.output(led1, False)
            GPIO.output(led2, False)
            GPIO.output(led3, False)
            presses = 0

        if curr_state == GPIO.LOW and last_state == GPIO.HIGH:
            presses = presses + 1
        while curr_state2 == GPIO.LOW:
            GPIO.output(led1, True)
            GPIO.output(led2, True)
            GPIO.output(led3, True)
            for i in range(0, 10):
                time.sleep(0.05)
                curr_state2 = GPIO.input(btn2)
                if curr_state2 == GPIO.HIGH:
                    break
            GPIO.output(led1, False)
            GPIO.output(led2, False)
            GPIO.output(led3, False)
            for i in range(0, 10):
                time.sleep(0.05)
                curr_state2 = GPIO.input(btn2)
                if curr_state2 == GPIO.HIGH:
                    break
        if curr_state2 == GPIO.HIGH and last_state2 == GPIO.LOW:
            GPIO.output(led1, False)
            GPIO.output(led2, False)
            GPIO.output(led3, False)

        last_state = curr_state
        last_state2 = curr_state2
        time.sleep(0.05)

        


except KeyboardInterrupt:
    print("finished")
finally:
    GPIO.cleanup()
