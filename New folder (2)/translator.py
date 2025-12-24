# Install library first if you haven't
# pip install googletrans==4.0.0-rc1

import tkinter as tk
from tkinter import messagebox
from google import Translator

# Function to translate text
def translate_text():
    try:
        text = input_text.get("1.0", tk.END).strip()
        if text == "":
            messagebox.showwarning("Input Error", "Please enter some text to translate!")
            return
        
        translator = Translator()
        translated = translator.translate(text, src='en', dest='ne')
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated.text)
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{str(e)}")

# Function to copy translated text to clipboard
def copy_to_clipboard():
    text = output_text.get("1.0", tk.END).strip()
    if text != "":
        root.clipboard_clear()
        root.clipboard_append(text)
        messagebox.showinfo("Copied", "Translated text copied to clipboard!")

# GUI setup
root = tk.Tk()
root.title("English → Nepali Translator")
root.geometry("500x400")
root.resizable(False, False)

# Input Label and Textbox
tk.Label(root, text="Enter English Text:", font=("Arial", 12)).pack(pady=5)
input_text = tk.Text(root, height=7, width=55, font=("Arial", 12))
input_text.pack(pady=5)

# Translate Button
translate_btn = tk.Button(root, text="Translate", font=("Arial", 12), bg="green", fg="white", command=translate_text)
translate_btn.pack(pady=10)

# Output Label and Textbox
tk.Label(root, text="Nepali Translation:", font=("Arial", 12)).pack(pady=5)
output_text = tk.Text(root, height=7, width=55, font=("Arial", 12))
output_text.pack(pady=5)

# Copy Button
copy_btn = tk.Button(root, text="Copy to Clipboard", font=("Arial", 12), bg="blue", fg="white", command=copy_to_clipboard)
copy_btn.pack(pady=10)

# Run GUI
root.mainloop()
