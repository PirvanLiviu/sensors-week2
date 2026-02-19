from RPi import GPIO
import time

GPIO.setmode(GPIO.BCM)

led1 = 9
led2 = 10
led3 = 11
btn = 20

GPIO.setup(led1, GPIO.OUT)
GPIO.setup(led2, GPIO.OUT)
GPIO.setup(led3, GPIO.OUT)
GPIO.setup(btn, GPIO.IN, pull_up_down=GPIO.PUD_UP)

try: 
    presses = 0
    last_state = GPIO.HIGH
    while True:
        # green
        GPIO.output(led1, True)
        for i in range(0, 100):
            curr_state = GPIO.input(btn)
            if curr_state == GPIO.LOW and last_state == GPIO.HIGH:
                print("let em pass")
                break
            ast_state = curr_state
            time.sleep(0.05)

        GPIO.output(led1, False)

        # yellow
        GPIO.output(led2, True)
        for i in range(0, 100):
            time.sleep(0.01)
        GPIO.output(led2, False)

        # red
        GPIO.output(led3, True)
        for i in range(0, 100):
            time.sleep(0.04)
        GPIO.output(led3, False)


except KeyboardInterrupt:
    print("finished")
finally:
    GPIO.cleanup()
