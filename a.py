from tkinter import *

root = Tk()
root.title("hi")
root.geometry("400x400")
root.config(bg="lightblue")

l1 = Label(text="hi", bg="white", height=2, width=10)
l2 = Label(text="hello", bg="black", height=2, width=10)
e1 = Entry()
e2 = Entry()

def display():
    try:
        number1 = int(e1.get())
        number2 = int(e2.get())
        product = number1 * number2
        text_box.insert(END, f"The * of {number1} and {number2} is {product}")
    except ValueError:
        text_box.insert(END, "Please enter valid numbers\n")

text_box = Text(height=10)
b1 = Button(text="submit", command=display, bg="green", fg="gray", height=2)

l1.pack()
l2.pack()
e1.pack()
e2.pack()
b1.pack()
text_box.pack()

root.mainloop()
