from Main_Page_GUI import App

def Janela_Label():
    Task_Sent = app.EntryTask.get()

    if Task_Sent != "":
        Already_Tasks = app.LabelJanela.cget("text")

        app.LabelJanela.configure(text=f"{Already_Tasks}\n-{Task_Sent}")

        app.EntryTask.delete(0, "end")       


if __name__ == "__main__":
    app = App()
    app.EntryButton.configure(command=Janela_Label)
    app.mainloop()