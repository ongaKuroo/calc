from tkinter import *
from tkinter import ttk

def sum(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error"


def button_click(number):
    """Appends the clicked number or operator to the screen."""
    current = display_var.get()
    display_var.set(current + str(number))

def clear_display():
    """Clears the calculation screen."""
    display_var.set("")

def calculate():
    """Parses the screen text, routes to your math functions, and shows the result."""
    expression = display_var.get()
    
    if not expression:
        return

    for operator in ["+", "-", "*", "/"]:
        if operator in expression:
            parts = expression.split(operator)
            
            if len(parts) == 2 and parts[0] != "" and parts[1] != "":
                num1 = float(parts[0])
                num2 = float(parts[1])
                
                if operator == "+":
                    result = sum(num1, num2)
                elif operator == "-":
                    result = subtract(num1, num2)
                elif operator == "*":
                    result = multiply(num1, num2)
                elif operator == "/":
                    result = divide(num1, num2)
                
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                    
                display_var.set(str(result))
                return
            
    display_var.set("Error")

root = Tk()
root.title("Calc")
root.geometry("350x400") 
root.resizable(False, False)  

display_var = StringVar()


display = ttk.Entry(root, textvariable=display_var, font=("Arial", 20), justify="right")
display.grid(row=0, column=0, columnspan=4, ipadx=10, ipady=15, padx=10, pady=15, sticky="nsew")

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

for i in range(4):
    root.columnconfigure(i, weight=1)
for i in range(1, 5):
    root.rowconfigure(i, weight=1)
    
    
for (text, row, col) in buttons:
    if text == 'C':
        action = clear_display
    elif text == '=':
        action = calculate
    else:
        action = lambda t=text: button_click(t)
        
    btn = ttk.Button(root, text=text, command=action)
    btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

root.mainloop()
