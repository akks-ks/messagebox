from tkinter import *
from tkinter import messagebox
root=Tk()
root.geometry("500x500")
def msg():
    messagebox.showwarning("Alert!","Stop virus found")
def msg1():
     messagebox.showerror('Error','Error found please check code')
def msg2():
       messagebox.showinfo("Info","display information")
def msg3():
     messagebox.showinfo("question","Answer with yes or no")
def msg4():
    messagebox.showinfo("confirm!","Are you sure you want to cancel?")
def msg5():
    messagebox.showinfo("Yes/No?","Do you wish to do this?")
def msg6():
      messagebox.showinfo("Retry","Do you want to retry code?")

    

button=Button(root,text="Scan for virus",command=msg)
button.place(x=40,y=50)
button=Button(root,text="Error message",command=msg1)
button.place(x=40,y=100)
button=Button(root,text="Info",command=msg2)
button.place(x=40,y=150)
button=Button(root,text="Ask a question",command=msg3)
button.place(x=40,y=200)
button=Button(root,text="Cancel",command=msg5)
button.place(x=40,y=250)
button=Button(root,text="question",command=msg4)
button.place(x=40,y=300)
button=Button(root,text="Yes/No?",command=msg6)
button.place(x=40,y=350)
button=Button(root,text="retry",command=msg6)


root.mainloop()
