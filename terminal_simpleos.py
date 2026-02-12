from datetime import datetime
import os
import time

if not os.path.exists('Files'):
    os.makedirs('Files')

os.system('cls' if os.name == 'nt' else 'clear')

bfiles = {"welcome.txt": "Hello, welcome to SimpleOS, the worlds most basic Operating System imaginable, as time goes on though, it'll be less simple."}

print("\nSimpleOS v1.0\n")
print("\nUse 'help' for commands and make sure to read 'welcome.txt'.\n")

while True:
    cmd = input("$ ").split()

    if not cmd:
        continue
    if cmd[0] == "ls":
        allfiles = set(bfiles.keys())
        allfiles.update(f for f in os.listdir('Files') if os.path.isfile(os.path.join('Files', f)))
        print("\n".join(sorted(allfiles)))
    
    elif cmd[0] == "cat":
        if len(cmd) < 2:
            print("Usage: cat <filename>")
        else:
            if cmd[1] in bfiles:
                print(bfiles[cmd[1]])
            else:
                filepath = os.path.join('Files', cmd[1])
                if os.path.exists(filepath):
                    with open(filepath, 'r') as f:
                        print(f.read())
                else:
                    print("File not found")

    elif cmd[0] == "clear":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Clearing Commands")
        time.sleep(0.3)
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\nSimpleOS v1.0\n")

    elif cmd[0] == "create":
        if len(cmd) < 2:
            print("Usage: create <filename>")
        else:
            content = input("Enter text: ")
            filepath = os.path.join('Files', cmd[1])
            with open(filepath, 'w') as f:
                f.write(content)
            print(f"Created {cmd[1]}")

    elif cmd[0] == "time":
        print(datetime.now().strftime("%I:%M %P"))

    elif cmd[0] == "exit":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Exiting SimpleOS")
        time.sleep(0.3)
        os.system('cls' if os.name == 'nt' else 'clear')
        break
    
    elif cmd[0] == "delete":
        if len(cmd) < 2:
            print("Usage: delete <filename>")
        else:
            if cmd[1] in bfiles:
                print("Cannot delete built-in file")
            else:
                filepath = os.path.join('Files', cmd[1])
                if os.path.exists(filepath):
                    os.remove(filepath)
                    print(f"Deleted {cmd[1]}")
                else:
                    print("File not found")

    elif cmd[0] == "help":
        print("Commands: delete = delete files, clear = clear commands, ls = list files, cat = open file, create = make file, time = display time, exit = shutdown")

    else:
        print("Command not found, try typing 'help' for a list of commands.")