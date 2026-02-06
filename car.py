# start , stop and quit any other I dont understand
command = ""
started = False


while True:
    command = input('>').lower()

    if command == 'start':
        if started:
            print('Car is already started.')
        else:
            started = True
            print('Car is ready to go')
    elif command == 'stop':
        if not started:
            print('Car is already stopped.')
        else:
            started = False
            print('Car stopped')

    elif command == 'help':
        print("""
start - to start the car
stop - to stop the car
quit - t0 quit the game
            """)
    elif command == 'quit':
        break
        
    else:
        print('I dont understand this')

