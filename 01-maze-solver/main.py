# Maze Solver - Kitronik :MOVE Motor
# Todo en un archivo para caber en la memoria del micro:bit

from microbit import i2c, pin3, pin8, pin12, pin13, pin14, pin0, display, Image, button_a, button_b, sleep
from neopixel import NeoPixel
import machine
import utime

# === PARAMETROS AJUSTABLES ===
WALL_THRESHOLD = 15
TURN_90_MS = 325
TURN_180_MS = 600
DRIVE_SPEED = 80
TURN_SPEED = 90
STEP_TIME_MS = 300

# === HARDWARE INIT ===
# Detectar version de placa
mv = 0
display.clear()
display.off()
pin3.write_digital(1)
sleep(100)
if pin12.read_digital() == 1:
    pin3.write_digital(0)
    sleep(100)
    if pin12.read_digital() == 0:
        mv = 20
display.on()

if mv == 0:
    try:
        i2c.write(0x62, b'\x00\x00', False)
        r = i2c.read(0x62, 1, False)
        if r[0] == 0:
            mv = 10
    except OSError:
        mv = 31

ws = None
if mv == 31:
    ws = NeoPixel(pin12, 2)
else:
    try:
        i2c.write(0x62, b'\x00\x00', False)
        i2c.write(0x62, b'\x01\x04', False)
        i2c.write(0x62, b'\x08\xaa', False)
    except OSError:
        pass

leds = NeoPixel(pin8, 4)

# === MOTOR CONTROL ===
def motor_on(m, d, s):
    s = min(max(int(s), 0), 255)
    if mv != 31:
        fwd = bytearray([0, 0])
        bwd = bytearray([0, 0])
        if m == "l":
            fwd[0], bwd[0] = 0x04, 0x05
        else:
            fwd[0], bwd[0] = 0x03, 0x02
        if d == "f":
            fwd[1] = s
        else:
            bwd[1] = s
        i2c.write(0x62, fwd, False)
        i2c.write(0x62, bwd, False)
    else:
        buf = bytearray(3)
        jmp = bytearray(3)
        ix = 1 if m == "l" else 0
        if m == "l":
            if d == "f":
                buf[0], jmp[0] = s, 255
            else:
                buf[1], jmp[1] = s, 255
        else:
            if d == "f":
                buf[1], jmp[1] = s, 255
            else:
                buf[0], jmp[0] = s, 255
        ws[ix] = (jmp[0], jmp[1], jmp[2])
        ws.show()
        sleep(1)
        ws[ix] = (buf[0], buf[1], buf[2])
        ws.show()

def motor_off(m):
    if mv != 31:
        if m == "l":
            i2c.write(0x62, b'\x04\x00', False)
            i2c.write(0x62, b'\x05\x00', False)
        else:
            i2c.write(0x62, b'\x02\x00', False)
            i2c.write(0x62, b'\x03\x00', False)
    else:
        ix = 1 if m == "l" else 0
        ws[ix] = (0, 0, 255)
        ws.show()

# === SENSOR ===
def dist():
    for _ in range(3):
        pin14.set_pull(pin14.NO_PULL)
        pin13.set_pull(pin13.NO_PULL)
        pin13.write_digital(0)
        utime.sleep_us(2)
        pin13.write_digital(1)
        utime.sleep_us(10)
        pin13.write_digital(0)
        p = machine.time_pulse_us(pin14, 1, 29155)
        if p > 0:
            return round((p * 0.0343) / 2)
        sleep(50)
    return 999

# === MOVIMIENTO ===
def set_leds(c):
    for i in range(4):
        leds[i] = c
    leds.show()

def stp():
    motor_off("l")
    motor_off("r")

def fwd(ms):
    set_leds((0, 20, 0))
    display.show(Image.ARROW_N)
    motor_on("l", "f", DRIVE_SPEED)
    motor_on("r", "f", DRIVE_SPEED)
    sleep(ms)
    stp()

def go_left():
    set_leds((0, 0, 20))
    display.show(Image.ARROW_W)
    motor_on("l", "r", TURN_SPEED)
    motor_on("r", "f", TURN_SPEED)
    sleep(TURN_90_MS)
    stp()
    sleep(200)

def go_right():
    set_leds((20, 20, 0))
    display.show(Image.ARROW_E)
    motor_on("l", "f", TURN_SPEED)
    motor_on("r", "r", TURN_SPEED)
    sleep(TURN_90_MS)
    stp()
    sleep(200)

def go_180():
    set_leds((20, 0, 0))
    display.show(Image.ARROW_S)
    motor_on("l", "f", TURN_SPEED)
    motor_on("r", "r", TURN_SPEED)
    sleep(TURN_180_MS)
    stp()
    sleep(200)

# === ALGORITMO ===
def maze_step():
    front = dist()
    display.scroll(str(front), delay=40)
    go_left()
    left = dist()
    display.scroll("L" + str(left), delay=40)
    if left > WALL_THRESHOLD:
        fwd(STEP_TIME_MS)
        return
    go_right()
    display.scroll("F" + str(front), delay=40)
    if front > WALL_THRESHOLD:
        fwd(STEP_TIME_MS)
        return
    go_right()
    right = dist()
    display.scroll("R" + str(right), delay=40)
    if right > WALL_THRESHOLD:
        fwd(STEP_TIME_MS)
        return
    go_right()

# === MAIN ===
mode = None
ts = 0
tests = ["Fwd", "Left", "Right", "180", "Dist"]

display.scroll("A=Maze B=Test", delay=60)
set_leds((15, 0, 15))

while True:
    if button_a.was_pressed():
        if mode == "m":
            mode = None
            stp()
            set_leds((0, 0, 0))
            display.show(Image.ASLEEP)
        else:
            mode = "m"
            display.show(Image.ARROW_N)
            set_leds((0, 20, 0))
            sleep(500)

    if button_b.was_pressed():
        if mode is None:
            mode = "t"
            ts = 0
            display.scroll(tests[0], delay=60)
        elif mode == "t":
            if ts == 0:
                fwd(1000)
                stp()
            elif ts == 1:
                go_left()
            elif ts == 2:
                go_right()
            elif ts == 3:
                go_180()
            elif ts == 4:
                display.scroll(str(dist()) + "cm", delay=60)
            ts = (ts + 1) % 5
            display.scroll(tests[ts], delay=60)
        else:
            mode = None
            stp()
            set_leds((0, 0, 0))
            display.scroll("Stop", delay=60)

    if mode == "m":
        maze_step()

    sleep(50)
