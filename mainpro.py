
import tkinter as tk      
import random             
import string             

# Function to generate a random password
def generate_password():
    length = entry_length.get()

    if not length.isdigit():
        result_label.config(text="Please enter a valid number.")
        return

    length = int(length)
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    result_label.config(text=f"Your password: {password}")


window = tk.Tk()
window.title("Password Generator")
window.geometry("300x200")


label = tk.Label(window, text="Enter password length:")
label.pack(pady=10)


entry_length = tk.Entry(window)
entry_length.pack()


generate_button = tk.Button(window, text="Generate Password", command=generate_password)
generate_button.pack(pady=10)


result_label = tk.Label(window, text="")
result_label.pack(pady=10)


window.mainloop()