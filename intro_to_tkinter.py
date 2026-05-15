import tkinter as tk
root = tk.Tk()
root.title("Tkinter Test")
root.geometry("300x200")

label = tk.Label(root, text="Tkinter funktioniert!")
label.pack(pady=80)


def button_aktion():
    print("Button wurde geklickt!")


button = tk.Button(root, text="Klicken", command=button_aktion)
button.pack()
# Hauptschleife starten
root.mainloop()
# more coming :D
