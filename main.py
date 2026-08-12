from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTK
root = Tk()
root.title("Denomination Counter")
root.configure(bg="#0018d6")
root.geometry("650x400")
upload = Image.open("cash greedy cat.jpg")
upload = upload.resize((300,300))
image = ImageTK.PhotoImage(upload)
label = Label(root, image=image, bg= "#757370")
label.place(x=180, y=20)
label1 = Label(root, text="Hey User! Welcome to Denomination Counter Application of CASH💰", bg="#2D9D98")
label1.place(relx=0.5, y=340, anchor=CENTER)
def msg():
    MsgBox = messagebox.showinfo("Alert⚠️","Do you want to calculate the denomination count?🤔")
    if MsgBox == "ok":
        topwin()
button1 = Button(root, text="Let's get started😈", command=msg, bg="#333333",fg= "#647593")
button1.place(x=260, y=360)
def topwin():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg="#AFD6D6")
    top.geometry("600x350+50+50")
    label = Label(top, text="Enter total amount", bg= "#757370")
    entry = Entry(top)
    lbl = Label(top, text="Enter number of notes for each nomination", bg= "#757370")
    l1 = Label(top, text="2000", bg="#548732")
    l2 = Label(top, text="500", bg="#548732")
    l3 = Label(top, text="100", bg="#548732")
    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    def calculator():
        try:
            amount = int(entry.get())
            note2000 = amount // 2000
            amount %= 2000
            note500 = amount // 500
            amount %= 500
            note100 = amount // 100
            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)
            t1.insert(END, note2000)
            t2.insert(END, note500)
            t3.insert(END, note100)
        except ValueError:
            messagebox.showerror("Error⚠️", "Please enter a valid number")
    btn = Button(top, text="Calculate", command=calculator, bg="brown", fg="#82A077")
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    lbl.place(x=140, y=170)
    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)
    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)
root.mainloop()