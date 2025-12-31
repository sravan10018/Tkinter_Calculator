import tkinter as tk
''' Imports Tkinter module tk is an alias for easy access'''
#Button click handler
def pres(v):
    entry.insert(tk.END,v)
    '''Called when a number or operator button is clicked Inserts the pressed value at the end of the Entry widget'''
def clear():
    entry.delete(0,tk.END)    
    '''Clears the calculator screen Deletes all characters from index 0 to End'''
def backspace():
    current = entry.get()
    if current:
        entry.delete(0, tk.END)
        entry.insert(0, current[:-1])
    '''Deletes the last character from the entry'''
#Calculation Function
def calc():
    try:
        result = eval(entry.get())
        '''entry.get() retrives the expression e.g.(2+6) eval() evaluates the string as a Python expression'''
        entry.delete(0, tk.END) #Clears the old expression
        entry.insert(0, result) #Displays result
    except:
            entry.delete(0, tk.END)
            entry.insert(0, "Invalid Expression")
            '''Handles invalid expression (e.g. 5++) Displays "Invalid Expression" instead of crashing'''
#Main window creation
root = tk.Tk() #creates the main application window
root.title("Calculator") #sets window title        
root.configure(bg="#1e1e1e")  #Sets background colour
root.resizable(False, False)   #Disables resizing of window
#Entry widget (Display Screen)
entry = tk.Entry(
     root,
     font=("Times new roman",20),
     bg="#2d2d2d",
     fg="white",
     bd=0,
     justify="right"
)
'''Text input field Acts as calculator display Right-aligned for better calculator look'''
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)
#Button Labels
buttons = [
     "7", "8", "9", "/",
     "4", "5", "6", "*",
     "1", "2", "3", "-",
     "0", ".", "=", "C",
]
'''Represent calculator buttons stored in list to reduce repetitive code'''
#Dynamic Button Creation
r=1
c=0
'''Rows and columns counter for grid layout'''
for b in buttons:
    if b == "=":
        cmd = calc
    elif b == "C":
        cmd = clear
    else:
        cmd = lambda x=b: pres(x)
    '''if button is "=" , call calc() elif "C", call clear() else, call pres() with the button value lambda x=b prevents late binding issues'''
    tk.Button(
        root,
        text=b,
        command=cmd, #these three lines creates a button widget
        font=("Calibri",14),
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/" else "#3a3a3a",
        fg="white",
        bd=0
    ).grid(row=r, column=c, padx=6, pady=6)
    c+=1
    if c==4:
        r+=1
        c=0
        '''moves to next row after 4 buttons'''
# Add + button separately
tk.Button(
    root,
    text="+",
    command=lambda: pres("+"),
    font=("Calibri",14),
    width=5,
    height=2,
    bg="#ff9500",
    fg="white",
    bd=0
).grid(row=5, column=0, padx=6, pady=6)
# Add backspace button
tk.Button(
    root,
    text="←",
    command=backspace,
    font=("Calibri",14),
    width=5,
    height=2,
    bg="#3a3a3a",
    fg="white",
    bd=0
).grid(row=5, column=1, padx=6, pady=6)

root.mainloop()