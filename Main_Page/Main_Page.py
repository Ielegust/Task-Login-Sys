import customtkinter as ctk


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Tasks")
        self.geometry("600x400")


        self.Titler = ctk.CTkLabel(self, text="DASHBOARD", width = 100)
        self.Titler.place(relx = 0.5, rely = 0.1, anchor = 'center')


if __name__ == "__main__":
    app = App()
    app.mainloop()