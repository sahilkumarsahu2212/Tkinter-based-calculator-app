import tkinter as tk

window=tk.Tk()
window.title("Calculator")
window.geometry("300x300")
lbl1=tk.Label(window,text="Number",font=("Arial",15))
lbl2=tk.Label(window,text="Number",font=("Arial",15))
lbl3=tk.Label(window,text="Result",font=("Arial",15))

e1=tk.Entry(window,width=15)
e2=tk.Entry(window,width=15)
e3=tk.Entry(window,width=15)
def addition():
    value1=eval(e1.get())    #x = eval("10 + 5")  print(x) 
    value2=eval(e2.get())
    value3=value1+value2
    e3.delete(0,tk.END)   #becuase we don't know the length,so we delete 0->END
    e3.insert(0,str(value3))
def subtration():
        value1=int(e1.get())
        value2=eval(e2.get())
        value3=value1-value2
        e3.delete(0,tk.END)
        e3.insert(0,str(value3))
def multiplication():
        value1=int(e1.get())
        value2=eval(e2.get())
        value3=value1*value2
        e3.delete(0,tk.END)
        e3.insert(0,str(value3))
def division():
        value1=int(e1.get())
        value2=eval(e2.get())
        value3=value1/value2
        e3.delete(0,tk.END)
        e3.insert(0,str(value3))
def floordiv():
        value1=int(e1.get())
        value2=eval(e2.get())
        value3=value1//value2
        e3.delete(0,tk.END)
        e3.insert(0,str(value3))
def module():
        value1=int(e1.get())
        value2=eval(e2.get())
        value3=value1%value2
        e3.delete(0,tk.END)
        e3.insert(0,str(value3))
def concatenation():
        value1=int(e1.get())
        value2=eval(e2.get())
        value3=value1**value2
        e3.delete(0,tk.END)
        e3.insert(0,str(value3))
b1=tk.Button(window,text="add",command=addition)
b2=tk.Button(window,text="sub",command=subtration)
b3=tk.Button(window,text="mul",command=multiplication)
b4=tk.Button(window,text="div",command=division)
b5=tk.Button(window,text="fldiv",command=floordiv)
b6=tk.Button(window,text="mod",command=module)
b7=tk.Button(window,text="con",command=concatenation)


lbl1.grid(row=1,column=0)
e1.grid(row=1,column=1)

lbl2.grid(row=2,column=0)
e2.grid(row=2,column=1)

lbl3.grid(row=3,column=0)
e3.grid(row=3,column=1)

b1.grid(row=5,column=0)
b2.grid(row=5,column=1)
b3.grid(row=6,column=0)
b4.grid(row=6,column=1)
b5.grid(row=7,column=0)
b6.grid(row=7,column=1)
b7.grid(row=8,column=0)

window.mainloop()