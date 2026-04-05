import customtkinter as ctk
import random

class SlotMachine(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.geometry("500x500")
        self.title("the slot machine game")
        ctk.set_appearance_mode("dark")

        #symbols
        self.symbols = ["A", "B", "C", "D"]

        #container that wheels will be in
        self.frame = ctk.CTkFrame(self)
        self.frame.pack(pady=20)

        #wheels value set to ? first
        self.wheel1 = ctk.CTkLabel(self.frame, text="?", font=("Aptos", 30))
        self.wheel1.grid(row=0, column=0, padx=15)

        self.wheel2 = ctk.CTkLabel(self.frame, text="?", font=("Aptos", 30))
        self.wheel2.grid(row=0, column=1, padx=15)

        self.wheel3 = ctk.CTkLabel(self.frame, text="?", font=("Aptos", 30))
        self.wheel3.grid(row=0, column=2, padx=15)

        self.result_label = ctk.CTkLabel(self, text="")
        self.result_label.pack(pady=15)

        self.button = ctk.CTkButton(self, text="spin", command=self.spin)
        self.button.pack(pady=15)

    def spin(self):
        #shows spinning first
        self.result_label.configure(text="spinning...")

        #spinning animation
        for i in range(8):
            self.wheel1.configure(text=self.symbols[random.randint(0, len(self.symbols) - 1)])
            self.wheel2.configure(text=self.symbols[random.randint(0, len(self.symbols) - 1)])
            self.wheel3.configure(text=self.symbols[random.randint(0, len(self.symbols) - 1)])
            self.update()
            self.after(80)

        #sets values to values
        a = self.symbols[random.randint(0, len(self.symbols) - 1)]
        b = self.symbols[random.randint(0, len(self.symbols) - 1)]
        c = self.symbols[random.randint(0, len(self.symbols) - 1)]

        #displays values
        self.wheel1.configure(text=a)
        self.wheel2.configure(text=b)
        self.wheel3.configure(text=c)

        #checks result
        if a == b == c:
            self.result_label.configure(text="jackpot")
        elif a == b or b == c or a == c:
            self.result_label.configure(text="win")
        else:
            self.result_label.configure(text="lose")

if __name__ == "__main__":
    app = SlotMachine()
    app.mainloop()