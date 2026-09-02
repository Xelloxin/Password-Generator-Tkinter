import json
import tkinter as tk
import random
from tkinter import messagebox
import pyperclip


window = tk.Tk()
window.title("Password Generator")
background = tk.PhotoImage(file="new_logo.png")
window.config(padx=30,pady=20,bg="cyan")

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def password_generator():
    password_entry.delete(0,tk.END)
    # Password Generator Project
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_list = [random.choice(letters) for _ in range(random.randint(8, 10))]
    password_list += [random.choice(symbols) for _ in range(random.randint(2, 4))]
    password_list += [random.choice(numbers) for _ in range(random.randint(2, 4))]

    random.shuffle(password_list)
    recommended_password = "".join(password_list)

    password_entry.insert(0,f"{recommended_password}")


def copy_password():
    password_to_copy = password_entry.get()
    if password_to_copy:
        pyperclip.copy(password_to_copy)
        messagebox.showinfo(title="Success", message=f"{password_to_copy} copied to Clipboard!")


# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password():

    website = website_entry.get().title()
    email = email_username_entry.get()
    user_password = password_entry.get()
    new_data = {
        website: {
            "email" : email,
            "password": user_password,
        }
    }

    if len(website) == 0 or len(email) == 0 or len(user_password) == 0:
        messagebox.showinfo(title="Error", message="Do not leave the field empty")

    else:
        is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered: \n"
                                                              f"Website: {website}\n"
                                                              f"Email: {email}\n"
                                                              f"Password: {user_password}\n"
                                                              f"\nIs it ok to save?")

        if is_ok:
            # with open(file="./passwords.txt", mode="a") as pw_file:
            #     pw_file.write(f"{website} | {email} | {user_password}\n")
            #     website_entry.delete(0, tk.END)
            #     password_entry.delete(0, tk.END)
            try:
                with open("data.json", "r") as data_file:
                    # Reading old Data
                    data = json.load(data_file)

            except FileNotFoundError:
                with open("data.json", "w") as data_file:
                    # Saving the updated data
                    json.dump(new_data, data_file, indent=4)

            else:
                # Updating old data with new data
                data.update(new_data)

                with open("data.json", "w") as data_file:
                    # Saving the updated data
                    json.dump(data, data_file, indent=4)

            finally:
                copy_pass = messagebox.askyesno(title="Saved", message="Do you want to Copy the password?")
                if copy_pass:
                    copy_password()
                else:
                    messagebox.showinfo(title="Saved", message="Saved successfully")
                website_entry.delete(0, tk.END)
                password_entry.delete(0, tk.END)


def search_password():
    web = website_entry.get().title()
    try:
        with open("data.json") as password_data:
            datas = json.load(password_data)

    except FileNotFoundError:
        messagebox.showinfo("Error!", f"No Data File Found!.")
    else:
        if len(web) == 0:
            messagebox.showinfo("Empty Field!", "No Input Given!")
        elif web in datas:
            web_data = datas[web]
            is_copy = messagebox.askyesno(f"{web}", "The details of the website is:\n"
                                                    f"email: {web_data["email"]}\n"
                                                    f"password: {web_data["password"]}\n"
                                                    f"\nDo you want to copy?")
            if is_copy:
                to_copy = web_data["password"]
                pyperclip.copy(to_copy)
                messagebox.showinfo(title="Success", message=f"{to_copy} copied to Clipboard!")
        else:
            messagebox.showinfo("Not Found", f"The password for {web} is not saved!")



# ---------------------------- UI SETUP ------------------------------- #


# Canvas Image
canvas = tk.Canvas(width=240, height=210,bg="cyan",highlightthickness=0)
logo_img = tk.PhotoImage(file="new_logo.png")
canvas.create_image(150, 100, image= logo_img)
canvas.grid(column=0,row=0,columnspan=3)


# labels
website_label = tk.Label(text="Website:",bg="cyan")
website_label.grid(column=0,row=1)

email_username = tk.Label(text="Email/Username:",bg="cyan")
email_username.grid(column=0,row=2)

password = tk.Label(text="Password:",bg="cyan")
password.grid(column=0,row=3)


# Entries
website_entry = tk.Entry(width=26)
website_entry.focus()
website_entry.grid(column=1,row=1)

email_username_entry = tk.Entry(width=44)
email_username_entry.insert(0, "abcdfg@gmail.com")
email_username_entry.grid(column=1,row=2,columnspan=2)

password_entry = tk.Entry(width=26)
password_entry.grid(column=1,row=3)

# Buttons
generate_password_button = tk.Button(text="Generate Password", width=14,highlightthickness=0,command=password_generator)
generate_password_button.grid(column=2,row=3)

# No columnspan if want to put the copy_button, and the width should be 22
add_button = tk.Button(text="Add", width=37, command=save_password)
add_button.grid(column=1,row=4,columnspan=2)

search_button = tk.Button(text="Search", width = 14,highlightthickness=0, command= search_password)
search_button.grid(column= 2, row=1)

# copy_button = tk.Button(text="Copy", width = 14, command=copy_password)
# copy_button.grid(column=2, row=4,columnspan=2)





window.mainloop()



