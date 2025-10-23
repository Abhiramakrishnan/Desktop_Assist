import subprocess

def open_calculator():
    try:
        subprocess.run("calc.exe", shell=True)
        print("Calculator opened successfully.")
    except Exception as e:
        print(f"Failed to open calculator: {e}")

def run_command():
    try:
        subprocess.run("start cmd.exe /k", shell=True)  # Keeps CMD open
        print("Command Executed successfully")
    except Exception as e:
        print("Failed to open cmd")

def run_command_dir():
    try:
        subprocess.run("start cmd.exe /k dir", shell=True)  # Runs `dir` command
        print("Directories listed")
    except Exception as e:
        print("Failed to run the command")

def print_desktop_dirs():
    try:
        subprocess.run('start cmd.exe /k "cd /d C:\\Users\\abhir\\Desktop && dir"', shell=True)
        print("Doing it!!!")
    except Exception as e:
        print("Failed to show all the directories on your desktop")