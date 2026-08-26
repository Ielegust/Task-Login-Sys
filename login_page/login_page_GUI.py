import customtkinter as ctk
import sys
from pathlib import Path


MAIN_PAGE_PATH = Path(__file__).resolve().parents[1] / "Main_Page"
sys.path.append(str(MAIN_PAGE_PATH))

from Main_Page_GUI import MainPage

class App(ctk.CTk):
    def __init__(self, login_function):
        super().__init__()

        self.title("Tasks")
        self.geometry("600x400")

        self.login_function = login_function

        self.label = ctk.CTkLabel(
            self,
            text="Login"
           )
        self.label.place(
            relx=0.5,
            rely=0.1,
            anchor="center"
        )
        self.Name = ctk.CTkEntry(
            self,
            placeholder_text="Put your name in here",
            width = 240,
            height = 45
        )
        self.Name.place(
            relx = 0.5,
            rely = 0.5,
            anchor = "center"
        )

        self.Password = ctk.CTkEntry(
            self,
            placeholder_text = "Put your password in here",
            width = 240,
            height = 45
        )
        self.Password.place(
            relx=0.5,
            rely=0.6,
            y=10,
            anchor="center"
        )

        self.Button = ctk.CTkButton(
            self,
            text="Send",
            width = 120,
            height = 55,
            command=self.send_login
        )
        self.Button.place(
            relx=0.5,
            rely = 0.8,
            anchor = "center"
        )

    def send_login(self):
        User_Name = self.Name.get()
        User_Password = self.Password.get()

        login_correto = self.login_function(
            User_Name,
            User_Password
        )

        if login_correto:
            self.abrir_main_page()
        else:
            print("Credenciaiss nao encontradas")

    def abrir_main_page(self):

        #Delete the Login screen from the Earth's Face
        for widget in self.winfo_children():
            widget.destroy()

        MainPage(self)

