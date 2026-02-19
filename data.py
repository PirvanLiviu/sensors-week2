from RPi import GPIO
import time
import csv 

GPIO.setmode(GPIO.BCM)
btn = 21
GPIO.setup(btn, GPIO.IN, pull_up_down=GPIO.PUD_UP)

try:
    last_state = GPIO.HIGH
    t = time.strftime("%Y%m%d_%H%M%S")
    filename = f"./data/{t}_button_state.csv"
    with open(filename, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["pin", "action", "timestamp"])
        while True:
            state = GPIO.input(btn)
            if state != last_state:
                action = "pressed"
                if state == GPIO.HIGH:
                    action = "released"

                t = time.strftime("%Y%m%d_%H%M%S")
                print("Edge detected; {}; {}".format(action, t))
                writer.writerow([btn, action, t])
            last_state = state
            time.sleep(0.25)
except Exception as e:
    print("finished")
    print(e)
finally:
    GPIO.cleanup()
