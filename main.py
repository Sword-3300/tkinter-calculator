import tkinter as tk
from tkinter import ttk
import sympy as sp

numbers = [str(i) for i in range(0, 10)]
functions = {
    "main_functions":
        {
            "clear": "C", "delete": "Del", "E": "E",
            "pi": "π", "openedbracket": "(", "closedbracket": ")",
            "divide": "÷", "trig_menu": "Trig", "multiply": "×",
            "subtract": "-", "exp_menu": "Exp", "add": "+",
            "negative": "+/-", "decimal": ".", "equals": "=",
            "number": None
        },
    "trig_functions":
        {
            "sin": "sin", "cos": "cos", "tan": "tan",
            "asin": "sin⁻¹", "acos": "cos⁻¹", "atan": "tan⁻¹"
        },
    "exp_functions":
        {
            "power": "aᵇ", "root": "ᵇ√a", "log": "logₐb", "reciprocal": "a⁻¹"
        }
}
formatting = {
    "superscript": {
        "1":"¹", "2":"²", "3":"³", "4":"⁴", "5":"⁵", "6":"⁶", "7":"⁷", "8":"⁸", "9":"⁹", "0":"⁰"
    },
    "subscript": {
        "1":"₁", "2":"₂", "3":"₃", "4":"₄", "5":"₅", "6":"₆", "7":"₇", "8":"₈", "9":"₉", "0":"₀"
    }
}
implicit_multiplication_allowed_symbols = ["closedbracket", "pi", "E"]
formatting_allowed_symbols = [*numbers, "decimal"]
subwindows_open = {}

# Creates a button and sends a signal to CONT when pressed
class Button:
    def __init__(self, function, row, col, calcCONT=None, rowspan=1, colspan=1, label=None, window: str = "main_functions"):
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
            Button("E", 3, 0),
            Button("pi", 3, 1),
            Button("openedbracket", 3, 2),
            Button("closedbracket", 3, 3),
            Button("divide", 3, 4),
            Button("trig_menu", 4, 0, rowspan=2),
            Button("number", 4, 1, label="7"),
            Button("number", 4, 2, label="8"),
            Button("number", 4, 3, label="9"),
            Button("multiply", 4, 4),
            Button("number", 5, 1, label="4"),
            Button("number", 5, 2, label="5"),
            Button("number", 5, 3, label="6"),
            Button("subtract", 5, 4),
            Button("exp_menu", 6, 0, rowspan=2),
            Button("number", 6, 1, label="1"),
            Button("number", 6, 2, label="2"),
            Button("number", 6, 3, label="3"),
            Button("add", 6, 4),
            Button("negative", 7, 1),
            Button("number", 7, 2, label="0"),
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
            Button("sin", 0, 0, window="trig_functions"),
            Button("cos", 0, 1, window="trig_functions"),
            Button("tan", 0, 2, window="trig_functions"),
            Button("asin", 1, 0, window="trig_functions"),
            Button("acos", 1, 1, window="trig_functions"),
            Button("atan", 1, 2, window="trig_functions"),
        ], 180)
                    subwindows_open["trig"].protocol("WM_DELETE_WINDOW", lambda: subwindows_open.pop("trig").destroy())
                else: subwindows_open.pop("trig").destroy()
            elif function == "exp_menu":
                if "exp" not in subwindows_open.keys():
                    #subwindows_open["exp"] = CalculatorSubwindow(self, calcGUI, (2, 2), [
            #Button("power", 0, 0, window="exp_functions"),
            #Button("root", 0, 1, window="exp_functions"),
            #Button("log", 1, 0, window="exp_functions"),
            #Button("reciprocal", 1, 1, window="exp_functions"),
        #], 440)
                    subwindows_open["exp"] = CalculatorSubwindow(self, calcGUI, (2, 2), [
            Button("power", 0, 0, window="exp_functions"),
            Button("root", 0, 1, window="exp_functions"),
            Button("log", 1, 0, window="exp_functions"),
            Button("reciprocal", 1, 1, window="exp_functions"),
        ], 200)
                    subwindows_open["exp"].protocol("WM_DELETE_WINDOW", lambda: subwindows_open.pop("exp").destroy())
                else:
                    subwindows_open.pop("exp").destroy()
            elif function == "equals":
                self.output_answer = evaluate(calcFUNC.output_expression_raw)
                self.calcGUI.change_output_answer_label(str(self.output_answer))
            elif function in functions["trig_functions"]:
                self.calcFUNC.add_element(function)
                self.calcFUNC.add_element("openedbracket")
            elif function in functions["exp_functions"]:
                if function == "log":
                    pass
                else: self.calcFUNC.add_element(function)
            else: self.calcFUNC.add_element(function)

        self.calcGUI.change_output_expression_label(raw_to_formatted(self.calcFUNC.output_expression_raw))


def evaluate(output_expression_raw):
    expression_eval = ""
    root_indexes = []
    for index, elem in enumerate(output_expression_raw):
        previous = output_expression_raw[index-1] if index != 0 else None
        is_implicit_multiplication = (previous in numbers or previous in implicit_multiplication_allowed_symbols)

        if elem in numbers: expression_eval += elem
        elif elem == "add": expression_eval += "+"
        elif elem == "subtract": expression_eval += "-"
        elif elem == "multiply": expression_eval += "*"
        elif elem == "divide": expression_eval += "/"
        elif elem == "openedbracket":
            if is_implicit_multiplication: expression_eval += "*("
            else: expression_eval += "("
        elif elem == "closedbracket": expression_eval += ")"
        elif elem == "pi":
            if is_implicit_multiplication: expression_eval += "*pi"
            else: expression_eval += "pi"
        elif elem == "E":
            if is_implicit_multiplication: expression_eval += "*E"
            else: expression_eval += "E"
        elif elem == "decimal": expression_eval += "."
        elif elem == "negative": expression_eval += "-"
        elif elem in functions["trig_functions"]:
            if is_implicit_multiplication: expression_eval += f"*{elem}"
            else: expression_eval += elem
        elif elem in functions["exp_functions"]:
            if elem == "power": expression_eval += "**"
            elif elem == "root":
                root_indexes.append(index)
                expression_eval += "r"
            elif elem == "reciprocal": expression_eval += "**(-1)"

    for root_index in root_indexes:
        prev_numbers = "".join(previous_numbers_excluding(output_expression_raw, root_index, formatting_allowed_symbols))
        next_numbers = "".join(next_numbers_excluding(output_expression_raw, root_index, formatting_allowed_symbols))
        expression_eval = expression_eval.replace(f"{prev_numbers}r{next_numbers}",f"{next_numbers}**(1/{prev_numbers})")

    try:
        result = sp.sympify(expression_eval).evalf()
        return result
    except:
        return "Error"

def raw_to_formatted(output_expression_raw): # Converts output_expression_raw into what is outputted on the screen
    output = []
    for index, elem in enumerate(output_expression_raw):
        if elem in numbers: output.append(elem)
        elif elem == "negative": output.append("-")
        elif elem == "power": output.append("^")
        elif elem == "reciprocal": output.append("⁻¹")
        elif elem == "root":
            prev_numbers = previous_numbers_excluding(output_expression_raw, index, formatting_allowed_symbols)
            degree_superscripted = [formatting["superscript"][i] for i in output[-len(prev_numbers):]]
            output[-len(prev_numbers):] = degree_superscripted
            output.append("√")
        else: output.append("".join([inner[elem] for inner in functions.values() if elem in inner]))
    return "".join(output)


def previous_numbers_excluding(lst, starting_index, allowed_symbols):
    result = []
    for elem in lst[starting_index-1::-1]:
        if elem in allowed_symbols:
            result.append(elem)
        else: break
    return result[::-1]
def next_numbers_excluding(lst, starting_index, allowed_symbols):
    result = []
    for elem in lst[starting_index+1::]:
        if elem in allowed_symbols:
            result.append(elem)
        else: break
    return result

if __name__ == "__main__":
    calcFUNC = CalculatorFUNC()
    calcCONT = CalculatorController(None, calcFUNC)
    calcGUI = CalculatorGUI(calcCONT)
    calcCONT.calcGUI = calcGUI
    calcGUI.mainloop()