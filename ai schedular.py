import os
import time
from datetime import datetime, timedelta

def open_music_file(file_name):
    file_path = f"BeatMachineRecords\\{file_name}"
    if os.path.exists(file_path):
        os.startfile(file_path)  # Windows
        # On macOS or Linux, you might use:
        # os.system(f"open {file_path}")  # macOS
        # os.system(f"xdg-open {file_path}")  # Linux
    else:
        print("File not found!")

# Schedule the task
command_time = datetime.strptime("21:11", "%H:%M").time()
current_time = datetime.now().time()

# Calculate how long to wait
wait_time = (datetime.combine(datetime.today(), command_time) - datetime.combine(datetime.today(), current_time)).total_seconds()

if wait_time < 0:
    wait_time += 86400  # Add a day in seconds if the time has already passed

time.sleep(wait_time)
open_music_file("vibe2.mp3")
