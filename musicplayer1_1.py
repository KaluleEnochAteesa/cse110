import tkinter as tk
from tkinter import filedialog
import pygame

class MusicPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Music Player")
        self.root.geometry("300x200")
        self.root.configure(bg="#084b83")

        pygame.mixer.init()

        self.current_song = ""
        self.paused = False

        self.label = tk.Label(root, text="No song loaded", bg="light green")
        self.label.pack(pady=10)

        self.play_button = tk.Button(root, text="Play", command=self.play_song, bg="light blue", relief="flat", highlightbackground="light blue", highlightthickness=2, bd=0)
        self.play_button.pack(pady=5)

        self.pause_button = tk.Button(root, text="Pause", command=self.pause_song, bg="light blue", relief="flat", highlightbackground="light blue", highlightthickness=2, bd=0)
        self.pause_button.pack(pady=5)

        self.stop_button = tk.Button(root, text="Stop", command=self.stop_song, bg="light blue", relief="flat", highlightbackground="light blue", highlightthickness=2, bd=0)
        self.stop_button.pack(pady=5)

        self.load_button = tk.Button(root, text="Load", command=self.load_song, bg="light blue", relief="flat", highlightbackground="light blue", highlightthickness=2, bd=0)
        self.load_button.pack(pady=5)

    def load_song(self):
        self.current_song = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
        if self.current_song:
            self.label.config(text=self.current_song)

    def play_song(self):
        if self.current_song:
            pygame.mixer.music.load(self.current_song)
            pygame.mixer.music.play()
            self.label.config(text="Playing: " + self.current_song)

    def pause_song(self):
        if self.paused:
            pygame.mixer.music.unpause()
            self.paused = False
            self.label.config(text="Playing: " + self.current_song)
        else:
            pygame.mixer.music.pause()
            self.paused = True
            self.label.config(text="Paused: " + self.current_song)

    def stop_song(self):
        pygame.mixer.music.stop()
        self.label.config(text="Stopped")

if __name__ == "__main__":
    root = tk.Tk()
    app = MusicPlayer(root)
    root.mainloop()
