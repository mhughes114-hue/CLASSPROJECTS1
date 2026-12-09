def SayHello(name):
    print("Hello " + name)

import tkinter as tk
gui = tk.Tk()
gui.geometry("300x300")
gui.title("CampFire")

##LblName = tk.Label(gui, text = "Emp Name")
## TxtName =

## FrmWindow = tk.Frame(gui)
label = tk.Label(gui, text="Enter your name")
txtInput = tk.Entry(gui)
BtnClicker = tk.Button(gui, text="Click this NOW", command=lambda: SayHello(txtInput.get()))



label.grid(row=0, column=0, padx=10, pady=30)
txtInput.grid(row=0, column=1, padx=10, pady=30)
BtnClicker.grid(row=1, column=0, padx=10, pady=30)



if __name__ == "__main__":
    gui.mainloop()

##if click multiply the amount of active windows


