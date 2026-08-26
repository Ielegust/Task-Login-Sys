from login_page_GUI import App
from Credentials import LIST

def login(User_Name, User_Password):
    List_Names, List_Passwords = LIST()

    for name, password in zip(List_Names, List_Passwords):
        if User_Name == name and User_Password == password:
            return True

    return False

if __name__ == "__main__":
    app = App(login)
    app.mainloop()