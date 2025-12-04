from customtkinter import *
from tkinter import messagebox, ttk, Toplevel
import database
import passwordGenerator

current_user_id = None



def add_data():
    global current_user_id

    if save_acc.get() == "" or save_user.get() == "" or save_pass.get() == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    check = database.acc_exists(save_acc.get(), save_user.get(), current_user_id)
    if check is not None:
        messagebox.showerror("Error", "Account is Already Registered with same username")
        return
    database.insert(current_user_id, save_acc.get(), save_user.get(), save_pass.get())
    tree_data()
    messagebox.showinfo("Success", "Data Added")
    save_acc.delete(0, END)
    save_user.delete(0, END)
    save_pass.delete(0, END)

def tree_data():
    global current_user_id

    passwords = database.fetch(current_user_id)

    tree.delete(*tree.get_children())

    for password in passwords:
        tree.insert('', END, values=password)

def open_generator_popup():
    popup = Toplevel(root)
    popup.title("Password Generator")
    popup.geometry("360x360")
    popup.resizable(False, False)
    popup.config(bg="#2b3038")

    title = CTkLabel(popup,text="Generate Password", font=("Times New Roman", 24, "bold"))
    title.pack(pady=10)

    pop_len = CTkEntry(popup,placeholder_text="Password Length", width=200)
    pop_len.pack(pady=10)

    digits = IntVar(value=1)
    uppercase = IntVar(value=1)
    lowercase = IntVar(value=1)
    symbols = IntVar(value=1)

    c1 = CTkCheckBox(popup, text="Include Digits", variable=digits)
    c1.pack(pady=5)

    c2 = CTkCheckBox(popup, text="Include Uppercase", variable=uppercase)
    c2.pack(pady=5)

    c3 = CTkCheckBox(popup, text="Include Lowercase", variable=lowercase)
    c3.pack(pady=5)

    c4 = CTkCheckBox(popup, text="Include Symbols", variable=symbols)
    c4.pack(pady=5)

    def generate_now():
        try:
            length = int(pop_len.get())
        except:
            messagebox.showerror("Error", "Enter a valid length")
            return
        result = passwordGenerator.generatepassword(
            length,
            numbers=digits.get(),
            special_chars=symbols.get(),
            uppercase=uppercase.get(),
            lowercase=lowercase.get(),
        )

        save_pass.delete(0, END)
        save_pass.insert(0, result)
        popup.destroy()
        messagebox.showinfo("Success", "Password Generated & Inserted")

    gen_btn = CTkButton(popup, text="Generate", width=150, command=generate_now, height=20)
    gen_btn.pack(pady=20)


def register_fun():
    if reg_user.get() == "" or reg_pass.get() == "" or reg_confirm.get() == "":
        messagebox.showerror("Error", "Please fill all fields")
        return
    if reg_pass.get() != reg_confirm.get():
        messagebox.showerror("Error", "Please Check Password! Passwords don't match")
        return
    database.register_user(reg_user.get(), reg_pass.get())
    messagebox.showinfo("Success", "Registered Successfully")
    reg_user.delete(0, END)
    reg_pass.delete(0, END)
    reg_confirm.delete(0, END)

def add_fun():
    open_dashboard()
    login_ui()

def login_fun():
    global current_user_id

    if login_user.get() == "" or login_pass.get() == "":
        messagebox.showerror("Error", "Please fill all fields")
        return
    check = database.authenticate(login_user.get())
    if check is None:
        messagebox.showerror("Error", "Username doesn't exist")
        return

    if login_pass.get() != check[2]:
        messagebox.showerror("Error", "Incorrect Password")
        return

    current_user_id = check[0]
    messagebox.showinfo("Success", "Login Successful")
    login_user.delete(0, END)
    login_pass.delete(0, END)
    open_dashboard()
    add_ui()

def open_dashboard():
    for widget in root.grid_slaves(row=1):
        widget.destroy()

def add_ui():
    global save_acc,save_user,save_pass,tree
    # Save
    save_frame = CTkFrame(root, fg_color=FRAME_BG, bg_color=WINDOW_BG)
    save_frame.grid(row=1, column=0, padx=40, pady=20, sticky="nsew")

    save_title = CTkLabel(save_frame, text="Add Password", font=("Times New Roman", 24))
    save_title.pack(pady=(40,25))

    save_acc = CTkEntry(save_frame, placeholder_text="Account Name", width=200)
    save_acc.pack(pady=10)

    save_user = CTkEntry(save_frame, placeholder_text="Account Username", width=200)
    save_user.pack(pady=10)

    save_pass = CTkEntry(save_frame, placeholder_text="Account Password", width=200)
    save_pass.pack(pady=10)

    gen_popup_btn = CTkButton(save_frame, text="Open Password Generator", width=180, command=open_generator_popup)
    gen_popup_btn.pack(pady=10)

    save_button = CTkButton(save_frame, text='Save', width=180, command=add_data)
    save_button.pack(pady=20)

    # Divider
    divider = CTkFrame(root, fg_color=FRAME_BG, width=5, corner_radius=20, bg_color=WINDOW_BG)
    divider.grid(row=1, column=1, sticky="ns", pady=40)

    # View
    view_frame = CTkFrame(root, fg_color=FRAME_BG, bg_color=WINDOW_BG)
    view_frame.grid(row=1, column=2, padx=40, pady=20, sticky="nsew")

    view_title = CTkLabel(view_frame, text="Saved Passwords", font=("Times New Roman", 24))
    view_title.pack(pady=(40,15))

    view_tree_frame = CTkFrame(view_frame, fg_color=FRAME_BG, bg_color=WINDOW_BG)
    view_tree_frame.pack(pady=10)

    style = ttk.Style()
    style.theme_use('alt')
    style.configure("Custom.Treeview",
                    background="#2b3038",
                    foreground="#e6eef6",
                    fieldbackground="#2b3038",
                    rowheight=34,
                    font=("Segoe UI", 11))
    style.configure("Custom.Treeview.Heading",
                    font=("Segoe UI", 12, "bold"),
                    background="#1f2430",
                    foreground="#e6eef6")
    style.map("Custom.Treeview", background=[('selected', '#4b9bf7')], foreground=[('selected', 'white')])
    style.map("Custom.Treeview.Heading",
              background=[("active", "#1f2430")],
              foreground=[("active", "#e6eef6")])

    treescrolly = ttk.Scrollbar(view_tree_frame, orient="vertical")
    treescrolly.grid(row=0, column=1, sticky="ns")

    tree = ttk.Treeview(view_tree_frame, yscrollcommand=treescrolly.set, style="Custom.Treeview")
    tree.grid(row=0, column=0, sticky="nsew")
    treescrolly.configure(command=tree.yview)

    tree['columns'] = ("Account Name", "Username", "Password")
    tree.heading("Account Name", text="Account Name")
    tree.heading("Username", text="Username")
    tree.heading("Password", text="Password")
    tree.config(show="headings")

    tree.column('Account Name', anchor='center', width=150)
    tree.column('Username', anchor='center', width=120)
    tree.column('Password', anchor='center', width=120)

    tree_data()


def login_ui():

    global reg_user, reg_pass, reg_confirm, login_user, login_pass
    # Register
    register_frame = CTkFrame(root, fg_color=FRAME_BG, bg_color=WINDOW_BG)
    register_frame.grid(row=1, column=0, padx=40, pady=20, sticky="nsew")

    reg_title = CTkLabel(register_frame, text="Register", font=("Times New Roman", 24))
    reg_title.pack(pady=(60, 20))

    reg_user = CTkEntry(register_frame, placeholder_text="Enter Username", width=260)
    reg_user.pack(pady=10)

    reg_pass = CTkEntry(register_frame, placeholder_text="Enter Password", show="*", width=260)
    reg_pass.pack(pady=10)

    reg_confirm = CTkEntry(register_frame, placeholder_text="Confirm Password", show="*", width=260)
    reg_confirm.pack(pady=10)

    reg_btn = CTkButton(register_frame, text="Register", width=150, command=register_fun)
    reg_btn.pack(pady=25)

    # Divider
    divider = CTkFrame(root, fg_color=FRAME_BG, width=5, corner_radius=20, bg_color=WINDOW_BG)
    divider.grid(row=1, column=1, sticky="ns", pady=40)

    # Login
    login_frame = CTkFrame(root, fg_color=FRAME_BG, bg_color=WINDOW_BG)
    login_frame.grid(row=1, column=2, padx=40, pady=20, sticky="nsew")

    login_title = CTkLabel(login_frame, text="Login", font=("Times New Roman", 24))
    login_title.pack(pady=(60, 20))

    login_user = CTkEntry(login_frame, placeholder_text="Enter Username", width=260)
    login_user.pack(pady=10)

    login_pass = CTkEntry(login_frame, placeholder_text="Enter Password", show="*", width=260)
    login_pass.pack(pady=10)

    login_btn = CTkButton(login_frame, text="Login", width=150, command=login_fun)
    login_btn.pack(pady=25)

# Window
WINDOW_BG = '#7f8cb5'
FRAME_BG = '#242424'
root = CTk()
root.title("Password Manager")
root.resizable(False,False)
root.geometry("900x550+350+100")
root.config(bg=WINDOW_BG)
mainLabel = CTkLabel(root, text="Password Manager", font=("Times New Roman", 32, "bold"), text_color='black', bg_color=WINDOW_BG)
mainLabel.grid(row=0, column=0, columnspan=3, pady=(20, 10))

root.grid_columnconfigure((0, 2), weight=1)
root.grid_rowconfigure(1, weight=1)

login_ui()
# add_ui()
# tree_data()
root.mainloop()