import tkinter as tk
from tkinter import massagebox
import random

WORDS = ["PYTHON","PROGRAMMING","SCREEN","DEVELOPER","KEYBORD","ALGORITHM","DATABASE"]

class HangmanGame :
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman with Screen")
        self.root.geometry("450x520")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=250, height=250, bg="white", highlightthickness=1, highlightbackground="gray")
        self.canvas.pack(pady=15)

        self.word_label = tk.Label(root, text="Wrong lett")