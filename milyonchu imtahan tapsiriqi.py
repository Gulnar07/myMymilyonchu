from tkinter import *

root = Tk()
root.title("Milyonçu oyunu")
root.geometry("700x700")
root.config(bg="#DBDCE7")

# Şəkili oxuyuruq
img = PhotoImage(file=r"C:\Users\lenovo\Documents\milyoncu.png")
img_label = Label(root, image=img)
img_label.image = img
img_label.place(x=0, y=0)  # place ilə şəkili yerləşdiririk

# Oyuna başla funksiyası
def start_game():
    img_label.place_forget()  # şəkili gizlədək
    
    welcome_label = Label(root, text="Xoş gəldiniz Milyonçu oyununa!", font=("Arial", 24, "bold"), bg="#DBDCE7")
    welcome_label.pack(pady=50)
    
    name_label = Label(root, text="Adınızı daxil edin:", font=("Arial", 16), bg="#DBDCE7")
    name_label.pack(pady=10)
    
    name_entry = Entry(root, font=("Arial", 16))
    name_entry.pack(pady=10)
    
    def confirm_name():
        player_name = name_entry.get()
        if player_name.strip() == "":
            warning_label.config(text="Zəhmət olmasa adınızı daxil edin!")
        else:
            welcome_label.config(text=f"Xoş gəldiniz, {player_name}!")
            name_label.pack_forget()
            name_entry.pack_forget()
            confirm_btn.pack_forget()
            warning_label.pack_forget()
    
    confirm_btn = Button(root, text="Başla", font=("Arial", 14), command=confirm_name)
    confirm_btn.pack(pady=10)
    
    warning_label = Label(root, text="", font=("Arial", 12), fg="red", bg="#DBDCE7")
    warning_label.pack()

# Düyməni şəkilin üstündə göstərmək üçün place istifadə edirik
start_btn = Button(root, text="Oyuna Başla", font=("Arial", 16), command=start_game)
start_btn.place(relx=0.5, rely=0.8, anchor=CENTER)  # şəkilin alt hissəsində mərkəzlə

root.mainloop()
