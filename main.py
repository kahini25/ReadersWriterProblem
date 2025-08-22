import tkinter as tk
from tkinter import ttk

import reader_file
import writer_file

def reader():
    reader_file.main()

def writer():
    writer_file.main()

# Main window
root = tk.Tk()
root.title("Reader-Writer Problem")
root.attributes('-fullscreen', True)
root.configure(bg='#dbd3a7')
root.bind('<Escape>', lambda e: root.destroy())

Title = tk.Label(text="Reader - Writer", font=('times new roman', 90, 'bold'), fg='#2C3E50', bg='#dbd3a7')
Title.place(relx=0.5, y=100, anchor='center')

# Get screen width and height
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# Button dimensions
button_width = 200
button_height = 150
button_spacing = 400  # space between buttons

# Calculate positions
total_button_width = (2 * button_width) + button_spacing
start_x = (screen_width - total_button_width) // 2
y_pos = 300

# Reader Button
reader_btn = tk.Button(text='Reader', font=('times new roman', 25, 'bold'), width=18, height=9, command=reader, bg= '#A8E6CF')
reader_btn.place(x=start_x-100, y=y_pos)

# Writer Button
writer_btn = tk.Button(text='Writer', font=('times new roman', 25, 'bold'), width=18, height=9, command= writer, bg = '#A0D8EF')
writer_btn.place(x=start_x + button_width + button_spacing, y=y_pos)

root.mainloop()