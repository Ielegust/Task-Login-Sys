import customtkinter as ctk


class MainPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.pack(fill="both", expand=True)

        #Configura 3 colunas no Grid
        self.grid_columnconfigure(0, weight = 1)
        self.grid_columnconfigure(1, weight = 1)
        self.grid_columnconfigure(2, weight = 1)
        self.grid_columnconfigure(3, weight = 1)
        self.grid_columnconfigure(4, weight = 1)
        self.grid_columnconfigure(5, weight = 1)

        #Configura 3 linhas no grid 
        self.grid_rowconfigure(0, weight = 1)
        self.grid_rowconfigure(1, weight = 1)
        self.grid_rowconfigure(2, weight = 1)
        self.grid_rowconfigure(3, weight = 1)
        self.grid_rowconfigure(4, weight = 1)
        self.grid_rowconfigure(5, weight = 1)

        self.Titler = ctk.CTkLabel(self, text="DASHBOARD", width = 100)
        self.Titler.place(relx = 0.5, rely = 0.1, anchor = 'center')

        self.EntryTask = ctk.CTkEntry(self, placeholder_text = "Write ur task", width = 150)
        self.EntryTask.grid(row = 1, column = 3)

        self.EntryButton = ctk.CTkButton(self, text="Send", height = 30, width = 50)
        self.EntryButton.grid(row = 1, column = 4)

        self.LabelJanela = ctk.CTkLabel(self, text = "Your Tasks:", justify = "left")
        self.LabelJanela.grid(row = 3, column = 3, sticky = "nw", pady = 20)

