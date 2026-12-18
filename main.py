import tkinter as tk
from tkinter import ttk
import sympy as sp

functions = {
    "main_window":
        {
            "clear": "C", "delete": "Del", "e": "e",
            "pi": "π", "openedbracket": "(", "closedbracket": ")",
            "divide": "÷", "trig_menu": "Trig", "multiply": "×",
            "subtract": "-", "exp_menu": "Exp", "add": "+",
            "negative": "+/-", "decimal": ".", "equals": "=",
            "number": None
        },
    "trig_window":
        {
            "sin": "sin", "cos": "cos", "tan": "tan",
            "asin": "sin⁻¹", "acos": "cos⁻¹", "atan": "tan⁻¹"
        },
    "exp_window":
        {
            "power": "aᵇ", "root": "ᵇ√a", "log": "logₐb", "reciprocal": "a⁻¹"
        }
}
formatting = {
    "superscript": {
        1:"¹", 2:"²", 3:"³", 4:"⁴", 5:"⁵", 6:"⁶", 7:"⁷", 8:"⁸", 9:"⁹", 0:"⁰", "e":"ᵉ", ".":"·"
    },
    "subscript": {
        1:"₁", 2:"₂", 3:"₃", 4:"₄", 5:"₅", 6:"₆", 7:"₇", 8:"₈", 9:"₉", 0:"₀", "e":"ₑ"
    }
}
implicit_multiplication_allowed_symbols = ["closedbracket", "pi", "e"]
subwindows_open = {}

# Creates a button and sends a signal to CONT when pressed
class Button:
    def __init__(self, function, row, col, calcCONT=None, rowspan=1, colspan=1, label=None, window: str = "main_window"):
        self.function = function
        self.row = row
        self.col = col
        self.rowspan = rowspan
        self.colspan = colspan
        self.calcCONT = calcCONT
        self.label = label

        if self.label != None:
            self.text = self.label
        else:
            self.text = functions[window][function]

    def draw_button(self, root):
        btn = ttk.Button(root, text=self.text, command=self.register_press)
        btn.grid(row=self.row, column=self.col, rowspan=self.rowspan, columnspan=self.colspan, sticky="nsew")

    def register_press(self):
        self.calcCONT.handle_outputs(self.function, self.label)

# Creats the main window and manages rendering output
class CalculatorGUI(tk.Tk):
    def __init__(self, calcCONT):
        super().__init__()
        self.calcCONT = calcCONT

        self.screen_width, self.screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f'300x480+{round(self.screen_width/2)}+{round(self.screen_height/2)}')
        self.resizable(False, False)
        self.title("Calculator")
        self.wm_iconphoto(False, tk.PhotoImage(file="icon.png"))

        for column in range(5):
            self.columnconfigure(column, weight=1, uniform="col")
        for row in range(8):
            self.rowconfigure(row, weight=1, uniform="row")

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
            button.calcCONT = self.calcCONT

    def change_output_expression_label(self, text: str):
        self.output_expression_label.configure(text=text)

    def change_output_answer_label(self, text: str):
        self.output_answer_label.configure(text=text)

# Creates subwindows
class CalculatorSubwindow(tk.Toplevel):
    def __init__(self, calcCONT, parent, gridsize: tuple, buttons: list[Button], additional_y_shift):
        super().__init__(parent)
        self.calcCONT = calcCONT
        self.buttons = buttons
        self.additional_y_shift = additional_y_shift

        self.geometry(f"{gridsize[0]*60}x{gridsize[1]*60}+{round(parent.screen_width/2) - gridsize[0]*60}+{round(parent.screen_height/2)+self.additional_y_shift}")
        self.resizable(False, False)
        self.title("")
        self.wm_iconphoto(False, tk.PhotoImage(file="transparent.png"))

        for column in range(gridsize[0]):
            self.columnconfigure(column, weight=1)
        for row in range(gridsize[1]):
            self.rowconfigure(row, weight=1)

        self.setup_buttons()

    def setup_buttons(self):
        for button in self.buttons:
            button.draw_button(self)
            button.calcCONT = self.calcCONT # Connects a button press to calcCONT

# Manages output_expression_raw
class CalculatorFUNC:
    def __init__(self):
        self.output_expression_raw = []

    def add_element(self, element):
        self.output_expression_raw.append(element)

    def clear(self):
        self.output_expression_raw = []

    def delete(self):
        self.output_expression_raw = self.output_expression_raw[:-1]

    def evaluate(self):
        return evaluate(self.output_expression_raw)

# Connects output_expression_raw to the GUI and handles outputs
class CalculatorController():
    def __init__(self, calcGUI: CalculatorGUI, calcFUNC: CalculatorFUNC):
        self.calcGUI = calcGUI
        self.calcFUNC = calcFUNC
        self.output_answer = ""

    def raw_to_formatted(self): # Converts output_expression_raw into what is outputted on the screen
        output = ""
        for index, elem in enumerate(calcFUNC.output_expression_raw):
            if isinstance(elem, int):
                output += str(elem)
            elif elem == "negative":
                output += "-"
            elif elem == "power":
                output += "^"
            elif elem == "reciprocal":
                output += "⁻¹"
            elif elem == "root":
                prev_numbers = previous_numbers_excluding(calcFUNC.output_expression_raw, index, ["e", ".", "π"])
                output = output.replace("".join([str(i) for i in prev_numbers]), "".join(formatting["superscript"][j] for j in prev_numbers))
                output += "√"
            else:
                output += "".join([inner[elem] for inner in functions.values() if elem in inner])
        return output

    def handle_outputs(self, function, label):
        if function == "number":
            self.calcFUNC.add_element(label)
        elif function:
            if function == "clear":
                self.calcFUNC.clear()
                self.calcGUI.change_output_answer_label("")
            elif function == "delete":
                self.calcFUNC.delete()
                self.calcGUI.change_output_answer_label("")
            elif function == "trig_menu":
                if "trig" not in subwindows_open.keys():
                    subwindows_open["trig"] = CalculatorSubwindow(self, calcGUI, (3, 2), [
            Button("sin", 0, 0, window="trig_window"),
            Button("cos", 0, 1, window="trig_window"),
            Button("tan", 0, 2, window="trig_window"),
            Button("asin", 1, 0, window="trig_window"),
            Button("acos", 1, 1, window="trig_window"),
            Button("atan", 1, 2, window="trig_window"),
        ], 180)
                    subwindows_open["trig"].protocol("WM_DELETE_WINDOW", lambda: subwindows_open.pop("trig").destroy())
                else: subwindows_open.pop("trig").destroy()
            elif function == "exp_menu":
                if "exp" not in subwindows_open.keys():
                    subwindows_open["exp"] = CalculatorSubwindow(self, calcGUI, (2, 2), [
            Button("power", 0, 0, window="exp_window"),
            Button("root", 0, 1, window="exp_window"),
            Button("log", 1, 0, window="exp_window"),
            Button("reciprocal", 1, 1, window="exp_window"),
        ], 440)
                    subwindows_open["exp"].protocol("WM_DELETE_WINDOW", lambda: subwindows_open.pop("exp").destroy())
                else:
                    subwindows_open.pop("exp").destroy()
            elif function == "equals":
                self.output_answer = evaluate(calcFUNC.output_expression_raw)
                self.calcGUI.change_output_answer_label(str(self.output_answer))
            elif function in functions["trig_window"]:
                self.calcFUNC.add_element(function)
                self.calcFUNC.add_element("openedbracket")
            elif function in functions["exp_window"]:
                if function == "log":
                    pass
                else: self.calcFUNC.add_element(function)
            else: self.calcFUNC.add_element(function)

        self.calcGUI.change_output_expression_label(self.raw_to_formatted())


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
    root_indexes = []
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
        elif elem in functions["trig_window"]:
            if is_implicit_multiplication:
                eval_expression += f"*{elem}"
            else:
                eval_expression += elem
        elif elem in functions["exp_window"]:
            if elem == "power":
                eval_expression += "^"
            elif elem == "root":
                root_indexes.append(index)
                eval_expression += "r"
            elif elem == "reciprocal":
                eval_expression += "**(-1)"

    token_to_sympy = {"e": "E", "decimal": "."}
    for root_index in root_indexes:
        prev_tokens = previous_numbers_excluding(expression_raw, root_index, ["e", "decimal", "pi"])
        next_tokens = next_numbers_excluding(expression_raw, root_index, ["e", "decimal", "pi"])
        prev_numbers_str = "".join(str(token_to_sympy.get(i, i)) for i in prev_tokens)
        next_numbers_str = "".join(str(token_to_sympy.get(i, i)) for i in next_tokens)
        eval_expression = eval_expression.replace(f"{prev_numbers_str}r{next_numbers_str}",f"{next_numbers_str}**(1/{prev_numbers_str})")

    print(eval_expression)

    try:
        result = format_evalf(sp.sympify(eval_expression).evalf())
        return result
    except:
        return "Error"

def previous_numbers_excluding(list, starting_index, allowed_symbols):
    result = []
    for elem in list[starting_index-1::-1]:
        if isinstance(elem, int) or elem in allowed_symbols:
            result.append(elem)
        else: break
    return result[::-1]
def next_numbers_excluding(list, starting_index, allowed_symbols):
    result = []
    for elem in list[starting_index+1::]:
        if isinstance(elem, int) or elem in allowed_symbols:
            result.append(elem)
        else: break
    return result

if __name__ == "__main__":
    calcFUNC = CalculatorFUNC()
    calcCONT = CalculatorController(None, calcFUNC)
    calcGUI = CalculatorGUI(calcCONT)
    calcCONT.calcGUI = calcGUI
    calcGUI.mainloop()