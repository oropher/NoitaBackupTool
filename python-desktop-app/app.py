import tkinter as tk
from tkinter import messagebox
import subprocess
import os

# Paths to batch files
SAVE_BAT = os.path.join(os.path.dirname(__file__), '..', 'save_bk.bat')
RESTORE_BAT = os.path.join(os.path.dirname(__file__), '..', 'restore_bk.bat')


def run_batch(batch_path, action_name):
    try:
        subprocess.run([batch_path], check=True, shell=True)
        messagebox.showinfo(f"{action_name} Complete", f"{action_name} completed successfully.")
    except Exception as e:
        messagebox.showerror(f"{action_name} Failed", f"Error running {batch_path}: {e}")


def save_action():
    run_batch(SAVE_BAT, "Backup")

def restore_action():
    run_batch(RESTORE_BAT, "Restore")


root = tk.Tk()
root.title("Noita Backup Utility")
root.geometry("300x120")

save_btn = tk.Button(root, text="Save", width=15, command=save_action)
save_btn.pack(pady=10)

restore_btn = tk.Button(root, text="Restore", width=15, command=restore_action)
restore_btn.pack(pady=10)

root.mainloop()
