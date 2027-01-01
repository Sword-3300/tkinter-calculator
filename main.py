import func
import gui

if __name__ == "__main__":
    gui.Button.output_symbols = func.output_symbols
    gui.Button.button_symbols = func.button_symbols

    calcFUNC = func.CalculatorFUNC()
    calcCONT = func.CalculatorController(None, calcFUNC)
    calcGUI = gui.CalculatorGUI(calcCONT)

    calcCONT.calcGUI = calcGUI
    calcGUI.mainloop()