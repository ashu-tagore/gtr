import os
import shlex
import subprocess

while True:
    line = input("gtr>") # prints the prompt 'gtr>', and waits for the user to enter a command

    # It splits the line into a list of strings, splitting on whitespace, while respecting quoted strings.
    # For eg: python "hello world.py" will be split into ['python', 'hello world.py']
    args = shlex.split(line)

    # If the user enters an empty line, it will skip the rest of the loop and prompt for input again.
    if not args:
        continue

    # If the first token, args[0] is "exit", it will break the loop and exit the shell.
    if args[0] == "exit":
        break

    # If the first token, args[0] is "cd", args[1] is the target directory and os.chdir moves our own process into it
    if args[0] == "cd":
        os.chdir(args[1])
        continue
    try:
        # asks Windows to run the command specified by args, and waits for it to finish.
        # If the command is not found, it will raise a FileNotFoundError exception.
        subprocess.run(args)
    except FileNotFoundError:
        print(f"gtr: command not found: {args[0]}")
