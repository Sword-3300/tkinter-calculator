import tkinter as tk
from tkinter import ttk
from tokens_commands import Token, Command


class Button:
    output_symbols = None
    button_symbols = None

    def __init__(self, function, row, col, calcCONT=None, rowspan=1, colspan=1, label=None, window: str = "m_w"):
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
            self.text = Button.button_symbols[window][function]

    def draw_button(self, root):
        btn = ttk.Button(root, text=self.text, command=self.register_press)
        btn.grid(row=self.row, column=self.col, rowspan=self.rowspan, columnspan=self.colspan, sticky="nsew")

    def register_press(self):
        self.calcCONT.handle_outputs(self.function, self.label)


class CalculatorGUI(tk.Tk):
    def __init__(self, calcCONT):
        super().__init__()
        self.calcCONT = calcCONT

        self.screen_width, self.screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f'300x480+{round(self.screen_width/2)}+{round(self.screen_height/2)}')
        self.resizable(False, False)
        self.title("Calculator")
        self.wm_iconphoto(False, tk.PhotoImage(file="icons/icon.png"))

        for column in range(5):
            self.columnconfigure(column, weight=1, uniform="col")
        for row in range(8):
            self.rowconfigure(row, weight=1, uniform="row")

        self.output_expression_label = ttk.Label(self, text="", font=("Arial", 20))
        self.output_expression_label.grid(row=0, columnspan=5, sticky="nsew")

        self.output_answer_label = ttk.Label(self, text="", font=("Arial", 20))
        self.output_answer_label.grid(row=1, columnspan=5, sticky="nsew")

        self.setup_buttons()

    def setup_buttons(self): # TODO: Could move all those button declarations into a global var for convinience
        buttons = [
            Button(Command.CLEAR, 2, 3),
            Button(Command.DELETE, 2, 4),
            Button(Token.E, 3, 0),
            Button(Token.PI, 3, 1),
            Button(Token.OPENED_BRACKET, 3, 2),
            Button(Token.CLOSED_BRACKET, 3, 3),
            Button(Token.DIVIDE, 3, 4),
            Button(Command.TRIG_MENU, 4, 0, rowspan=2),
            Button("number", 4, 1, label="7"),
            Button("number", 4, 2, label="8"),
            Button("number", 4, 3, label="9"),
            Button(Token.MULTIPLY, 4, 4),
            Button("number", 5, 1, label="4"),
            Button("number", 5, 2, label="5"),
            Button("number", 5, 3, label="6"),
            Button(Token.SUBTRACT, 5, 4),
            Button(Command.EXP_MENU, 6, 0, rowspan=2),
            Button("number", 6, 1, label="1"),
            Button("number", 6, 2, label="2"),
            Button("number", 6, 3, label="3"),
            Button(Token.ADD, 6, 4),
            Button(Token.NEGATIVE, 7, 1),
            Button("number", 7, 2, label="0"),
            Button(Token.DECIMAL, 7, 3),
            Button(Command.EQUALS, 7, 4)
        ]
        for button in buttons:
            button.calcCONT = self.calcCONT
            button.draw_button(self)

    def change_output_expression_label(self, text: str):
        self.output_expression_label.configure(text=text)

    def change_output_answer_label(self, text: str):
        self.output_answer_label.configure(text=text)


class CalculatorSubwindow(tk.Toplevel):
    def __init__(self, calcCONT, parent, gridsize: tuple, buttons: list[Button], additional_y_shift):
        super().__init__(parent)
        self.calcCONT = calcCONT
        self.buttons = buttons
        self.additional_y_shift = additional_y_shift

        self.geometry(f"{gridsize[0]*60}x{gridsize[1]*60}+{round(parent.screen_width/2) - gridsize[0]*60}+{round(parent.screen_height/2)+self.additional_y_shift}")
        self.resizable(False, False)
        self.title("")
        self.wm_iconphoto(False, tk.PhotoImage(file="icons/transparent.png"))

        for column in range(gridsize[0]):
            self.columnconfigure(column, weight=1)
        for row in range(gridsize[1]):
            self.rowconfigure(row, weight=1)

        self.setup_buttons()

    def setup_buttons(self):
        for button in self.buttons:
            button.draw_button(self)
            button.calcCONT = self.calcCONT # Connects a button press to calcCONT