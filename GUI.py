import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("Click me")
window.geometry("300x200")

score = 0

# Function that runs when button is clicked
def click_me():
    global score
    score += 1
    label.config(text=f"score: {score}")

# Label to show score
label = tk.Label(window, text="score: 0", font=("Ariel", 16))
label.pack(pady = 20)

# Button
button = tk.Button(window, text="Click Me!", font=("Arial", 14), command=click_me)
button.pack()

# Start the game loop
window.mainloop()