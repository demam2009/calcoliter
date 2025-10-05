import tkinter as tk
import math

# إنشاء النافذة
root = tk.Tk()
root.title("الآلة الحاسبة العلمية - demam")
root.geometry("360x550")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

expression = ""

def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

def clear():
    global expression
    expression = ""
    equation.set("")

def equalpress():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("خطأ")
        expression = ""

# دوال علمية
def sin():
    global expression
    try:
        expression = str(math.sin(math.radians(float(expression))))
        equation.set(expression)
    except:
        equation.set("خطأ")
        expression = ""

def cos():
    global expression
    try:
        expression = str(math.cos(math.radians(float(expression))))
        equation.set(expression)
    except:
        equation.set("خطأ")
        expression = ""

def tan():
    global expression
    try:
        expression = str(math.tan(math.radians(float(expression))))
        equation.set(expression)
    except:
        equation.set("خطأ")
        expression = ""

def sqrt():
    global expression
    try:
        expression = str(math.sqrt(float(expression)))
        equation.set(expression)
    except:
        equation.set("خطأ")
        expression = ""

def log():
    global expression
    try:
        expression = str(math.log10(float(expression)))
        equation.set(expression)
    except:
        equation.set("خطأ")
        expression = ""

def exp():
    global expression
    try:
        expression = str(math.exp(float(expression)))
        equation.set(expression)
    except:
        equation.set("خطأ")
        expression = ""

# حقل الإدخال
equation = tk.StringVar()
entry = tk.Entry(root, textvariable=equation, font=("Arial", 22), bg="#333", fg="white", bd=5, justify="right")
entry.grid(row=0, column=0, columnspan=5, ipadx=8, ipady=10, pady=10)

# الأزرار الأساسية
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3), ("C",1,4),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3), ("√",2,4),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3), ("^",3,4),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3), ("log",4,4),
    ("sin",5,0), ("cos",5,1), ("tan",5,2), ("π",5,3), ("e",5,4)
]

# إنشاء الأزرار
for (text, row, col) in buttons:
    if text == "=":
        tk.Button(root, text=text, bg="#0f0", fg="black", font=("Arial", 16), command=equalpress).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    elif text == "C":
        tk.Button(root, text=text, bg="#f00", fg="white", font=("Arial", 16), command=clear).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    elif text == "√":
        tk.Button(root, text=text, bg="#555", fg="white", font=("Arial", 16), command=sqrt).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    elif text == "sin":
        tk.Button(root, text=text, bg="#555", fg="white", font=("Arial", 16), command=sin).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    elif text == "cos":
        tk.Button(root, text=text, bg="#555", fg="white", font=("Arial", 16), command=cos).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    elif text == "tan":
        tk.Button(root, text=text, bg="#555", fg="white", font=("Arial", 16), command=tan).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    elif text == "log":
        tk.Button(root, text=text, bg="#555", fg="white", font=("Arial", 16), command=log).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    elif text == "^":
        tk.Button(root, text=text, bg="#555", fg="white", font=("Arial", 16), command=lambda: press("**")).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    elif text == "π":
        tk.Button(root, text=text, bg="#555", fg="white", font=("Arial", 16), command=lambda: press(str(math.pi))).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    elif text == "e":
        tk.Button(root, text=text, bg="#555", fg="white", font=("Arial", 16), command=lambda: press(str(math.e))).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    else:
        tk.Button(root, text=text, bg="#333", fg="white", font=("Arial", 16), command=lambda t=text: press(t)).grid(row=row, column=col, sticky="nsew", padx=4, pady=4)

# ضبط حجم الأعمدة والصفوف
for i in range(6):
    root.rowconfigure(i, weight=1)
for i in range(5):
    root.columnconfigure(i, weight=1)

root.mainloop()
