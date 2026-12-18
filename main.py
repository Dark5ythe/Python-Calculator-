import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]


# adding row and coloum count 

row_count = len(button_values)
coloum_count = len(button_values[0])


# Adding colors 

color_light_gray = "#D4D4D2"  
color_black = "#1C1C1C"  
color_dark_gray = "#505050" 
color_orange = "#FF9500" 
color_white = "#FFFFFF"


# window setup 

window = tkinter.Tk() #creates window
window.title("Calculator")
window.resizable(False, False)
window.mainloop()




