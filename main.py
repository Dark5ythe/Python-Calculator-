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

frame = tkinter.Frame(window)
label = tkinter.Label(frame , text = "0" , font=("Arial" , 45) , background=color_black, foreground=color_white, anchor="e")

frame.pack()
label.grid(row= 0 , column=0 , columnspan= coloum_count , sticky="we")


for row in range(row_count):
    for column in range(coloum_count):
        value = button_values[row][column]
        button = tkinter.Button(frame , text= value , font=("Arial" , 30) ,width =coloum_count-1 , height = 1,
                                command = lambda value = value:button_clicked())
        
        # Adding colors
        if value in top_symbols:
            button.config(foreground=color_black , background= color_dark_gray)
        elif value in right_symbols:
            button.config(foreground=color_white , background= color_orange)
        else:
            button.config(foreground=color_white , background=color_dark_gray)
        button.grid(row = row+1 , column = column)

def button_clicked(value):
    pass

# centering windows
window.update()
window_width = window.winfo_depth()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()


window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_width/2) - (window_height/2))

# format of window centering 

window.geometry(f"{window_width} x {window_height}+{window_x}+{window_y}")

window.mainloop()




 