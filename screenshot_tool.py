import tkinter as tk
from PIL import ImageGrab
import time
import os
from datetime import datetime

# Folder where screenshots will be saved
SAVE_FOLDER = r"c:\Users\aarav\OneDrive\Documents\11th Grade\SAT\Practice Tests\Practice Test #1"

# Create folder if it doesn't exist
os.makedirs(SAVE_FOLDER, exist_ok=True)

def take_screenshot():
    # Wait 2 seconds after button click
    root.after(2000, capture_screen)

def capture_screen():
    # Create timestamped filename
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(SAVE_FOLDER, f"screenshot_{timestamp}.png")

    # Take screenshot
    screenshot = ImageGrab.grab()

    # Save image
    screenshot.save(filename)

    status_label.config(text=f"Saved:\n{filename}")

# Create window
root = tk.Tk()
root.title("Screenshot Tool")
root.geometry("300x150")

# Button
btn = tk.Button(
    root,
    text="Take Screenshot",
    font=("Arial", 14),
    command=take_screenshot
)
btn.pack(pady=20)

# Status label
status_label = tk.Label(root, text="")
status_label.pack()

# Run app
root.mainloop()
