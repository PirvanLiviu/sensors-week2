from RPi import GPIO
import time
import csv 

GPIO.setmode(GPIO.BCM)
btn = 21
GPIO.setup(btn, GPIO.IN, pull_up_down=GPIO.PUD_UP)

try:
    t = time.strftime("%Y%m%d_%H%M%S")
    filename = f"./data/{t}_button_state.csv"
    with open(filename, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["pin", "time_pressed", "time"])
        while True:
            state = GPIO.input(btn)
            tm = 0
            if state == GPIO.LOW:
                while state == GPIO.LOW:
                    time.sleep(0.1)
                    tm = tm + 1
                    state = GPIO.input(btn)
                t = time.strftime("%Y%m%d_%H%M%S")
                print(f"button pressed for {tm} at {t}")
                writer.writerow([btn, tm/10, t])

            time.sleep(0.25)
except Exception as e:
    print("finished")
    print(e)
finally:
    GPIO.cleanup()
