import json
import tkinter as tk
from locale import normalize
from tkinter import messagebox
import random
import pyperclip

DEFAULT_EMAIL = 'a@b.com'
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = []

    password_list = [random.choice(letters) for _ in range(nr_letters)]
    password_list += [random.choice(symbols) for _ in range(nr_symbols)]
    password_list += [random.choice(numbers) for _ in range(nr_numbers)]
    random.shuffle(password_list)

    password = ""
    for char in password_list:
      password += char

    print(f"Your password is: {password}")
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
    pyperclip.copy(password)
# ---------------------------- SEARCH -------------------------------------- #
def find_password():
    website = website_entry.get()
    if website == "":
        messagebox.showerror("Error", "Please enter a website name to search for")
    else:
        try:
            with open("data.json", "r") as data_file:
                # reading old data
                data = json.load(data_file)

        except FileNotFoundError:
            messagebox.showerror("Error", "No data file found")
        else:
            normalize_keys = {key.lower(): key for key in data.keys()}
            if website.lower() in normalize_keys:
                original_key = normalize_keys[website.lower()]
                site_info = data[original_key]
                messagebox.showinfo(f"{original_key}", f"Email:{site_info["email"]} \nPassword: {site_info['password']}")

            else:
                messagebox.showerror("Error", "No details for the website exist")


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
    website =website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            'email': email,
            'password': password
        }
    }

    # data_write_string = f"{website} | {email} | {password}"

    if len(website) ==0 or len(email) ==0 or len(password) ==0:
        messagebox.showinfo("Error", "Please complete all three fields before saving")
        pass
    else:
        try:
            with open("data.json", "r") as data_file:
                # reading old data
                data = json.load(data_file)

        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                # reading old data
                data = json.dump(new_data, data_file, indent=4)
        else:
            data.update(new_data)
            with open("data.json", "w") as data_file:
                # writing data
                json.dump(data, data_file, indent=4)
        finally:
            website_entry.delete(0, tk.END)
            password_entry.delete(0, tk.END)
# ---------------------------- UI SETUP ------------------------------- #
window = tk.Tk()
# window.geometry("240x240")
window.title("Password Manager")
window.config(padx=20, pady=20, bg='white')
#canvas
canvas = tk.Canvas(width=300, height=200, bg="white", highlightthickness=0)
logo_image = tk.PhotoImage(file='logo.png')
canvas.create_image(150, 100, image=logo_image)
canvas.grid(row=0, column=0, columnspan=3)

#rows
website_label = tk.Label(text="Website: ", bg='white', fg='black')
website_label.grid(row=1, column=0)
website_entry = tk.Entry(bg='white', fg='black', borderwidth=1, highlightthickness=0)
website_entry.grid(row=1, column=1, columnspan=2, sticky="EW", pady=1)
generate_password_button = tk.Button(command=find_password, width=12, text="Search", bg='white', fg='black', highlightbackground='white')
generate_password_button.grid(row=1, column=2, sticky="EW")
website_entry.focus()

email_label = tk.Label(text="Email: ", bg='white', fg='black')
email_label.grid(row=2, column=0)
email_entry = tk.Entry(bg='white', fg='black', borderwidth=1, highlightthickness=0)
email_entry.grid(row=2, column=1, columnspan=2, sticky="EW", pady=1)
email_entry.insert(0, DEFAULT_EMAIL)

password_label = tk.Label(text="Password: ", bg='white', fg='black')
password_label.grid(row=3, column=0)
password_entry = tk.Entry(bg='white', fg='black', borderwidth=1, highlightthickness=0)
password_entry.grid(row=3, column=1, sticky="EW", pady=1)
generate_password_button = tk.Button(command=generate_password, width=12, text="Generate Password", bg='white', fg='black', highlightbackground='white')
generate_password_button.grid(row=3, column=2, sticky="EW")
#
add_button = tk.Button(width=35,text="Add", bg='white', fg='black', highlightbackground='white', command=save_password)
add_button.grid(row=4, column=1, columnspan=2, sticky="EW")
window.mainloop()