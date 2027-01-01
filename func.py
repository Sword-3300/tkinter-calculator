import sympy as sp
import gui
from tokens_commands import Token, Command

output_symbols = {
    "m_w": {
        Token.ADD: "+",
        Token.SUBTRACT: "-",
        Token.MULTIPLY: "×",
        Token.DIVIDE: "÷",
        Token.PI: "π",
        Token.E: "E",
        Token.OPENED_BRACKET: "(",
        Token.CLOSED_BRACKET: ")",
        Token.DECIMAL: ".",
        Token.NEGATIVE: "-",
        Command.CLEAR: "C",
        Command.DELETE: "Del",
        Command.EQUALS: "=",
        Command.TRIG_MENU: "Trig",
        Command.EXP_MENU: "Exp",
    },
    "t_w": {
        Token.SIN: "sin",
        Token.COS: "cos",
        Token.TAN: "tan",
        Token.ASIN: "sin⁻¹",
        Token.ACOS: "cos⁻¹",
        Token.ATAN: "tan⁻¹",
    },
    "e_w": {
        Token.POWER: "^",
        Token.ROOT: "√",
        Token.LOG: "log",
        Token.RECIPROCAL: "⁻¹"
    }
}
button_symbols = {
    "m_w": {
        Token.ADD: "+",
        Token.SUBTRACT: "-",
        Token.MULTIPLY: "×",
        Token.DIVIDE: "÷",
        Token.PI: "π",
        Token.E: "e",
        Token.OPENED_BRACKET: "(",
        Token.CLOSED_BRACKET: ")",
        Token.DECIMAL: ".",
        Token.NEGATIVE: "-",
        Command.CLEAR: "C",
        Command.DELETE: "Del",
        Command.EQUALS: "=",
        Command.TRIG_MENU: "Trig",
        Command.EXP_MENU: "Exp",
    },
    "t_w": {
        Token.SIN: "sin",
        Token.COS: "cos",
        Token.TAN: "tan",
        Token.ASIN: "sin⁻¹",
        Token.ACOS: "cos⁻¹",
        Token.ATAN: "tan⁻¹",
    },
    "e_w": {
        Token.POWER: "aᵇ",
        Token.ROOT: "ᵇ√a",
        Token.LOG: "logₐb",
        Token.RECIPROCAL: "a⁻¹"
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
numbers = [str(i) for i in range(0, 10)] # STRS, NOT INTS !!!
implicit_multiplication_allowed_symbols = ["closedbracket", "pi", "E"]
formatting_allowed_symbols = [*numbers]
subwindows_open = {}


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


class CalculatorController():
    def __init__(self, calcGUI: gui.CalculatorGUI, calcFUNC: CalculatorFUNC):
        self.calcGUI = calcGUI
        self.calcFUNC = calcFUNC
        self.output_answer = ""

    def handle_outputs(self, function, label):
        if function == "number":
            self.calcFUNC.add_element(label)
        elif function:
            if function == Command.CLEAR:
                self.calcFUNC.clear()
                self.calcGUI.change_output_answer_label("")
            elif function == Command.DELETE:
                self.calcFUNC.delete()
                self.calcGUI.change_output_answer_label("")
            elif function == Command.TRIG_MENU:
                if "trig" not in subwindows_open.keys():
                    subwindows_open["trig"] = gui.CalculatorSubwindow(self, self.calcGUI, (3, 2), [
            gui.Button(Token.SIN, 0, 0, window="t_w"),
            gui.Button(Token.COS, 0, 1, window="t_w"),
            gui.Button(Token.TAN, 0, 2, window="t_w"),
            gui.Button(Token.ASIN, 1, 0, window="t_w"),
            gui.Button(Token.ACOS, 1, 1, window="t_w"),
            gui.Button(Token.ATAN, 1, 2, window="t_w"),
        ], 180)
                    subwindows_open["trig"].protocol("WM_DELETE_WINDOW", lambda: subwindows_open.pop("trig").destroy())
                else: subwindows_open.pop("trig").destroy()
            elif function == Command.EXP_MENU:
                if "exp" not in subwindows_open.keys():
                    subwindows_open["exp"] = gui.CalculatorSubwindow(self, self.calcGUI, (2, 2), [
            gui.Button(Token.POWER, 0, 0, window="e_w"),
            gui.Button(Token.ROOT, 0, 1, window="e_w"),
            gui.Button(Token.LOG, 1, 0, window="e_w"),
            gui.Button(Token.RECIPROCAL, 1, 1, window="e_w"),
        ], 200) # 440
                    subwindows_open["exp"].protocol("WM_DELETE_WINDOW", lambda: subwindows_open.pop("exp").destroy())
                else:
                    subwindows_open.pop("exp").destroy()
            elif function == Command.EQUALS:
                self.output_answer = evaluate(self.calcFUNC.output_expression_raw)
                self.calcGUI.change_output_answer_label(str(self.output_answer))
            elif function in output_symbols["t_w"]:
                self.calcFUNC.add_element(function)
                self.calcFUNC.add_element(Token.OPENED_BRACKET)
            else: self.calcFUNC.add_element(function)
        # TODO: Move button declaration to gui.py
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

    try: return sp.sympify(expression_eval).evalf()
    except: return "Error"

def raw_to_formatted(output_expression_raw):
    output = []
    for index, elem in enumerate(output_expression_raw):
        if elem in numbers:
            output.append(elem)
        elif elem == Token.ROOT:
            prev_numbers = previous_numbers_excluding(output_expression_raw, index, formatting_allowed_symbols)
            degree_superscripted = [formatting["superscript"][i] for i in output[-len(prev_numbers):]]
            output[-len(prev_numbers):] = degree_superscripted
            output.append(output_symbols["e_w"][Token.ROOT])
        else:
            output.append("".join([inner[elem] for inner in output_symbols.values() if elem in inner]))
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