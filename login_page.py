from login_page_GUI import App
from Credentials import LIST

def Login(User_Name, User_Password):
    List_Names, List_Passwords = LIST()

    if User_Name in List_Names and User_Password in List_Passwords:
        print("logou")
    else:
        print("credenciais nao encontradas")


if __name__ == "__main__":
    app = App(Login)
    app.mainloop()