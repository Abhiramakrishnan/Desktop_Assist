import asyncio
from src.Operations.OpenCMDTest import open_calculator, run_command, run_command_dir, print_desktop_dirs
from src.Communication.RasaCommunicator import send_to_rasa

async def handle_command(user_text):
    if "calculator" in user_text:
        print("Opening calculator...")
        open_calculator()
        return "opened calculator."

    if "command prompt" in user_text:
        print("Opening command prompt....")
        run_command()
        return "Opened command prompt"

    if "print " or "abhiram" in user_text:
        print("Opening command prompt and printing the directories")
        run_command_dir()
        return "Printed the directories"

    if "Desktop directories" or "all desktop folders" in user_text:
        print("Doing it!!!")
        print_desktop_dirs()
        return "These are your folders in Desktop"

    # Send the rest of the text to Rasa asynchronously
    return await send_to_rasa(user_text)



