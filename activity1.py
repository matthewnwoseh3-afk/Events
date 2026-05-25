from tkinter import *
window = Tk()
window.title("Event handeler")
window.geometry("300x300")
def hander_keypress(event):
    print(event.char)
window.bind("<Key>", hander_keypress)
def handle_click(event):
    print("\nThe button was clicked!")

button = Button(text="Click Me!")
button.pack()
button.bind("<Button-1>", handle_click)
window.mainloop()        