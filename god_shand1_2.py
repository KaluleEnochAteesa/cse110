import os
import time
import subprocess
import requests
import speech_recognition as sr
import cv2
import tkinter as tk
from tkinter import filedialog, messagebox
import pygame

class GodShand1:
    def __init__(self, root):
        self.root = root
        self.root.title("GodShand1")
        self.root.geometry("400x300")
        self.root.configure(bg="light green")

        pygame.mixer.init()

        self.current_song = ""
        self.paused = False

        self.label = tk.Label(root, text="No song loaded", bg="light green")
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, width=50)
        self.entry.pack(pady=5)

        self.send_button = tk.Button(root, text="Send", command=self.send_command, bg="light blue", relief="flat", highlightbackground="light blue", highlightthickness=2, bd=0)
        self.send_button.pack(pady=5)

        self.mic_button = tk.Button(root, text="🎤", command=self.voice_command, bg="light blue", relief="flat", highlightbackground="light blue", highlightthickness=2, bd=0)
        self.mic_button.pack(pady=5)

        self.status_bar = tk.Label(root, text="Status: Ready", bg="light green", anchor='w')
        self.status_bar.pack(side='bottom', fill='x')

        self.tasks = {}
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

    def voice_command(self):
        with self.microphone as source:
            self.status_bar.config(text="Status: Listening...")
            audio = self.recognizer.listen(source)
        try:
            command = self.recognizer.recognize_google(audio)
            self.status_bar.config(text=f"Status: Command received: {command}")
            self.execute_program(command)
        except sr.UnknownValueError:
            self.status_bar.config(text="Status: Sorry, I did not understand that.")
        except sr.RequestError:
            self.status_bar.config(text="Status: Sorry, my speech service is down.")

    def send_command(self):
        command = self.entry.get()
        self.status_bar.config(text=f"Status: Command received: {command}")
        self.execute_program(command)

    def execute_program(self, program_name):
        # Check if the program exists in the system
        if os.path.isfile(program_name):
            try:
                subprocess.call([program_name])
                self.status_bar.config(text=f"Status: Executed {program_name}")
            except Exception as e:
                self.status_bar.config(text=f"Status: Error executing {program_name}: {e}")
        else:
            self.download_program(program_name)

    def download_program(self, program_name):
        # Implement program download from the internet
        self.status_bar.config(text=f"Status: Downloading {program_name}...")
        try:
            url = f"https://example.com/{program_name}"
            response = requests.get(url)
            with open(program_name, 'wb') as file:
                file.write(response.content)
            self.status_bar.config(text=f"Status: {program_name} downloaded successfully.")
        except Exception as e:
            self.status_bar.config(text=f"Status: Error downloading {program_name}: {e}")

    def schedule_task(self, task_name, task_time):
        self.tasks[task_name] = task_time
        self.status_bar.config(text=f"Status: Task '{task_name}' scheduled for {task_time}.")

    def execute_scheduled_tasks(self):
        while True:
            current_time = time.time()
            for task_name, task_time in list(self.tasks.items()):
                if current_time >= task_time:
                    self.execute_program(task_name)
                    del self.tasks[task_name]
            time.sleep(60)  # Check every minute

if __name__ == "__main__":
    root = tk.Tk()
    app = GodShand1(root)
    root.mainloop()
