import tkinter as tk
from tkinter import ttk
import sympy as sp

functions = {"clear":"C", "delete":"Del", "e":"e",
         "pi":"π", "openedbracket":"(", "closedbracket":")",
         "divide":"÷", "trig_menu":"Trig", "multiply":"×",
         "subtract":"-", "exp_menu":"Exp", "add":"+",
         "negative":"+/-", "decimal":".", "equals":"=",
         "number":None,
         "sin":"sin", "cos":"cos", "tan":"tan",
         "asin":"sin⁻¹", "acos":"cos⁻¹", "atan":"tan⁻¹"}
trig_functions = ["sin", "cos", "tan", "asin", "acos", "atan"]
implicit_multiplication_allowed_symbols = ["closedbracket", "pi", "e"]


class Button:
    def __init__(self, function, row, col, CALCFUNC=None, rowspan=1, colspan=1, label=None):
        self.function = function
        self.row = row
        self.col = col
        self.rowspan = rowspan
        self.colspan = colspan
        self.CALCFUNC = CALCFUNC
        self.label = label

        if self.label != None:
            self.text = self.label
        else:
            self.text = functions[function]

    def draw_button(self, root):
        btn = ttk.Button(root, text=self.text, command=self.register_press)
        btn.grid(row=self.row, column=self.col, rowspan=self.rowspan, columnspan=self.colspan, sticky="nsew")

    def register_press(self):
        self.CALCFUNC.send_to_CALCFUNC(self.function, self.label)


class CalculatorGUI(tk.Tk):
    def __init__(self, CALCFUNC):
        super().__init__()
        self.CALCFUNC = CALCFUNC

        self.screen_width, self.screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
        #self.geometry("300x450")
        self.geometry(f'300x450+{round(self.screen_width/2)}+{round(self.screen_height/2)}')
        self.resizable(False, False)
        self.title("Calculator")
        self.wm_iconphoto(False, tk.PhotoImage(file="icon.png"))

        for column in range(5):
            self.columnconfigure(column, weight=1)
        for row in range(8):
            self.rowconfigure(row, weight=1)

        self.output_expression_label = ttk.Label(self, text="", font=("Arial", 20))
        self.output_expression_label.grid(row=0, columnspan=5, sticky="nsew")

        self.output_answer_label = ttk.Label(self, text="", font=("Arial", 20))
        self.output_answer_label.grid(row=1, columnspan=5, sticky="nsew")

        self.setup_buttons()

    def setup_buttons(self):
        buttons = [
            Button("clear", 2, 3),
            Button("delete", 2, 4),
            Button("e", 3, 0),
            Button("pi", 3, 1),
            Button("openedbracket", 3, 2),
            Button("closedbracket", 3, 3),
            Button("divide", 3, 4),
            Button("trig_menu", 4, 0, rowspan=2),
            Button("number", 4, 1, label=7),
            Button("number", 4, 2, label=8),
            Button("number", 4, 3, label=9),
            Button("multiply", 4, 4),
            Button("number", 5, 1, label=4),
            Button("number", 5, 2, label=5),
            Button("number", 5, 3, label=6),
            Button("subtract", 5, 4),
            Button("exp_menu", 6, 0, rowspan=2),
            Button("number", 6, 1, label=1),
            Button("number", 6, 2, label=2),
            Button("number", 6, 3, label=3),
            Button("add", 6, 4),
            Button("negative", 7, 1),
            Button("number", 7, 2, label=0),
            Button("decimal", 7, 3),
            Button("equals", 7, 4)
        ]
        for button in buttons:
            button.draw_button(self)
            button.CALCFUNC = self.CALCFUNC

    def change_output_expression_label(self, text: str):
        self.output_expression_label.configure(text=text)

    def change_output_answer_label(self, text: str):
        self.output_answer_label.configure(text=text)


class CalculatorSubwindow(tk.Toplevel):
    def __init__(self, CALCFUNC, parent, gridsize: tuple):
        super().__init__(parent)
        self.CALCFUNC = CALCFUNC

        self.geometry(f"{gridsize[0]*60}x{gridsize[1]*60}+{round(self.screen_width/2)}+{round(self.screen_height/2)}")
        self.resizable(False, False)
        self.title("")
        self.wm_iconphoto(False, tk.PhotoImage(file="transparent.png"))

        for column in range(gridsize[0]):
            self.columnconfigure(column, weight=1)
        for row in range(gridsize[1]):
            self.rowconfigure(row, weight=1)

        self.setup_buttons()

    def setup_buttons(self):
        buttons = [
            Button("sin", 0, 0),
            Button("cos", 0, 1),
            Button("tan", 0, 2),
            Button("asin", 1, 0),
            Button("acos", 1, 1),
            Button("atan", 1, 2),
        ]
        for button in buttons:
            button.draw_button(self)
            button.CALCFUNC = self.CALCFUNC


class CalculatorFUNC:
    def __init__(self):
        self.output_expression_raw = []
        self.output_answer = ""
        self.CALCGUI = None

    def raw_to_formatted(self): # This function converts array into what is outputted on the screen
        output = ""
        for elem in self.output_expression_raw:
            if elem in range(0,10): # Is number?
                output += str(elem)
            elif elem == "negative":
                output += "-"
            else:
                output += functions[elem]
        return output

    def send_to_CALCFUNC(self, function, label):
        if function == "number":
            self.output_expression_raw.append(label) # Write number
        elif function:
            if function == "clear":
                self.output_expression_raw = [] # C button
                self.CALCGUI.change_output_answer_label("")
            elif function == "delete":
                self.output_expression_raw = self.output_expression_raw[:-1] # Del button
                self.CALCGUI.change_output_answer_label("")
            elif function == "trig_menu":
                trig_window = CalculatorSubwindow(self, self.CALCGUI, (3, 2))
            elif function == "exp_menu":
                pass # Open exp menu
            elif function == "equals":
                self.output_answer = evaluate(self.output_expression_raw)
                self.CALCGUI.change_output_answer_label(str(self.output_answer))
            elif function == "negative":
                self.output_expression_raw.append("negative")
            elif function in trig_functions:
                self.output_expression_raw.append(function)
                self.output_expression_raw.append("openedbracket")
            else:
                self.output_expression_raw.append(function) # Other buttons

        self.CALCGUI.change_output_expression_label(self.raw_to_formatted())
        print(self.output_expression_raw) # DEBUG


def format_evalf(num):
    if abs(num) < 1: return num

    s = str(num)

    if "." in s:
        int_pt, dec_pt = s.split(".")
        if "00000" in dec_pt:
            dec_pt = dec_pt.split("00000")[0]
        return f"{int_pt}.{dec_pt}" if dec_pt else f"{int_pt}"
    else:
        return s

def evaluate(expression_raw):
    eval_expression = ""
    for index, elem in enumerate(expression_raw):
        previous = expression_raw[index-1] if index != 0 else None
        is_implicit_multiplication = (isinstance(previous, int) or previous in implicit_multiplication_allowed_symbols)

        if isinstance(elem, int):
            eval_expression += str(elem)
        elif elem == "add":
            eval_expression += "+"
        elif elem == "subtract":
            eval_expression += "-"
        elif elem == "multiply":
            eval_expression += "*"
        elif elem == "divide":
            eval_expression += "/"
        elif elem == "openedbracket":
            if is_implicit_multiplication:
                eval_expression += "*("
            else:
                eval_expression += "("
        elif elem == "closedbracket":
            eval_expression += ")"
        elif elem == "pi":
            if is_implicit_multiplication:
                eval_expression += "*pi"
            else:
                eval_expression += "pi"
        elif elem == "e":
            if is_implicit_multiplication:
                eval_expression += "*E"
            else:
                eval_expression += "E"
        elif elem == "decimal":
            eval_expression += "."
        elif elem == "negative":
            eval_expression += "-"
        elif elem in trig_functions:
            if is_implicit_multiplication:
                eval_expression += f"*{elem}"
            else:
                eval_expression += elem

    try:
        result = format_evalf(sp.sympify(eval_expression).evalf())
        return result
    except:
        return "Error"


if __name__ == "__main__":
    calcFUNC = CalculatorFUNC()
    calcGUI = CalculatorGUI(calcFUNC)
    calcFUNC.CALCGUI = calcGUI
    calcGUI.mainloop()