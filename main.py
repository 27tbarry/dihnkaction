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

motorMove=True
def Action(action, generic_bool):
    # command to run code based on
    action = action.lower()

    # just move 360 degrees
    if action == "go":
        print(f"moving arm (reverse? {generic_bool})...")
        # if generic_bool is true, go backwards
        stepper_step(0.001, 512, generic_bool)
            
    if action=="grab":
        grabby(True)
    if action=="ngrab":
        grabby(False)
    
    if action == "help" or action == "h":
        print("Type commands in the format <command_name> <argument>")
        print("Example: 'go forward' or 'go ' moves arm forwards, 'go back' moves arm in reverse.")

def grabby(grab):
    print("ahah ok")
    if grab:
        print("yeah im grabbing it")
        motorMove=True

    else:
        print("OK STOPPING NOW")
        motorMove=False

try:
    while True:
        # ask for user input: <command> <arg>
        value = input("COMMAND 😈 : ")
        # check for a space between command and arg
        if value.find(' ') == -1:
            print("Need two arguments. Ex: go 1")
            continue
        # split into two vars
        command, arg = value.split(' ')

        # if arg is 'back' or '0', arg=True
        # otherwise default to false
        if arg.lower() == 'back' or arg == '0':
            arg = True
        else:
            arg = False
        #Command(value)
        Action(command, arg)

except KeyboardInterrupt:
    pass