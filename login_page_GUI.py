import customtkinter as ctk


class App(ctk.CTk):
    def __init__(self, login_function):
        super().__init__()
        self.title("Tasks")
        self.geometry("600x400")

        self.login_function = login_function

        # Exemplo de widget
        self.label = ctk.CTkLabel(self, text="Login")
        self.label.place(relx = 0.5, rely = 0.1, anchor = 'center')

#        self.botao = ctk.CTkButton(self, text="Clique", command=self.acao)
#       self.botao.pack(pady=10)

        #Name Entry
        self.Name = ctk.CTkEntry(self, placeholder_text="Put your name in here", width = 240, height = 45)
        self.Name.place(relx=0.5, rely = 0.5, anchor = 'center')

        #Password Entry
        self.Password = ctk.CTkEntry(self, placeholder_text = "Put your password in here", width = 240, height = 45)
        self.Password.place(relx = 0.5, rely = 0.6, y = 10, anchor = 'center')

        #Login Button
        self.Button = ctk.CTkButton(self, text = "Send", width = 120, height = 55, command = self.send_login)
        self.Button.place(relx = 0.5, rely = 0.8, anchor = 'center')

    

        #login logica
    def send_login(self):
            User_Name = self.Name.get()
            User_Password = self.Password.get()

            self.login_function(User_Name, User_Password)

    def main_tab(self):
        super().__init__()
        self.title("Tasks")
        self.geometry("600x400")

        self.bottun = ctk.CTkButton(self, text="Bttest", width = 100, height = 100, command = self.click)
        self.bottun.grid(row=0, column=0)

        def click(self):
            print("click")