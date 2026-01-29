from gpiozero import OutputDevice
from time import sleep

# Define GPIO pins
IN1 = OutputDevice(17)
IN2 = OutputDevice(18)
IN3 = OutputDevice(27)
IN4 = OutputDevice(22)

# Define step sequence
step_seq = [
    [1, 0, 0, 1],
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [0, 1, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
]

step_seq2 = [
    [1,0,0,0],
    [0,1,0,0],
    [0,0,1,0],
    [0,0,0,1]
]


def set_step(w1, w2, w3, w4):
    IN1.value = w1
    IN2.value = w2
    IN3.value = w3
    IN4.value = w4

def stepper_step(delay, steps, reverse=False):
    for _ in range(steps):
        #create new step_seq to manipulate
        cur_step_seq = step_seq.copy()
        if reverse:
            cur_step_seq.reverse()

        for step in cur_step_seq:
            set_step(step[0], step[1], step[2], step[3])
            sleep(delay)

try:
    while True:
        stepper_step(0.0001, 512)  # Rotate forward
        sleep(1)
        stepper_step(0.001, 512, True) # Rotate backward
        sleep(1)
except KeyboardInterrupt:
    pass


