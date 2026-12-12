
loop_count = 0

while loop_count < 3:
    command = input("> ")

    if command.lower() == "start":
        print("Car Started!!!")
    elif command.lower() == "stop":
        print("Car Stoped!!!")
    elif command.lower() == "exit":
        break
    else:
        print("Invalied!!!")
