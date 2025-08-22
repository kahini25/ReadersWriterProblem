import tkinter as tk
from tkinter import ttk

def main():
    # Main window
    root = tk.Tk()
    root.title("Writer Mode")
    root.attributes('-fullscreen', True)
    root.configure(bg='#F0BE6F')
    root.bind('<Escape>', lambda e: root.destroy())

    # Screen dimensions
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # Rectangle (Database)
    rect_width = 450
    rect_height = 750
    x1 = (screen_width - rect_width) // 2
    y1 = (screen_height - rect_height) // 2
    x2 = x1 + rect_width
    y2 = y1 + rect_height

    canvas = tk.Canvas(root, bg='#F0BE6F', highlightthickness=0)
    canvas.pack(fill='both', expand=True)

    canvas.create_rectangle(x1, y1, x2, y2, fill='white', outline='white')
    canvas.create_text((screen_width // 2, y1 + 40), text="DATABASE",
                       font=('Arial', 32, 'bold'), fill='black')

    container = tk.Frame(root)
    container.place(x=x1 + 20, y=y1 + 80, width=rect_width - 40, height=rect_height - 100)

    scroll_canvas = tk.Canvas(container, bg='white')
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=scroll_canvas.yview)
    scrollable_frame = tk.Frame(scroll_canvas, bg='white')

    scrollable_frame.bind(
        "<Configure>",
        lambda e: scroll_canvas.configure(
            scrollregion=scroll_canvas.bbox("all")
        )
    )

    scroll_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    scroll_canvas.configure(yscrollcommand=scrollbar.set)

    scroll_canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    readers = []
    writers = []

    def update_buttons():
        if readers:
            add_reader_btn.config(state='disabled')
            add_writer_btn.config(state='disabled')
        elif writers:
            add_reader_btn.config(state='disabled')
            add_writer_btn.config(state='normal')
        else:
            add_reader_btn.config(state='normal')
            add_writer_btn.config(state='normal')

    def add_reader():
        frame = tk.Frame(scrollable_frame, bg='#B3D0C6', width=80, height=80)
        frame.grid(padx=10, pady=10)
        frame.pack_propagate(False)

        label = tk.Label(frame, text="Reader", bg='#B3D0C6')
        label.pack()

        btn = tk.Button(frame, text='-', command=lambda: remove_reader(frame), width=3, height=1)
        btn.pack()

        readers.append(frame)
        update_grid()
        update_buttons()

    def remove_reader(frame):
        frame.destroy()
        readers.remove(frame)
        update_grid()
        update_buttons()

    def add_writer():
        frame = tk.Frame(scrollable_frame, bg='lightblue', width=80, height=80)
        frame.grid(padx=10, pady=10)
        frame.pack_propagate(False)

        label = tk.Label(frame, text="Writer", bg='lightblue')
        label.pack()

        btn = tk.Button(frame, text='−', command=lambda: remove_writer(frame), width=3, height=1)
        btn.pack()

        writers.append(frame)
        update_grid()
        update_buttons()

    def remove_writer(frame):
        frame.destroy()
        writers.remove(frame)
        update_grid()
        update_buttons()

    def update_grid():
        all_frames = readers + writers
        for i, frame in enumerate(all_frames):
            row = i // 4
            col = i % 4
            frame.grid(row=row, column=col, padx=10, pady=10)

    # Buttons & Labels
    button_frame = tk.Frame(root, bg='#F0BE6F')
    button_frame.place(x=100, y=y1 + 80)

    reader_label = tk.Label(button_frame, text="Reader", font=('Arial', 20, 'bold'), fg='white', bg='#F0BE6F')
    reader_label.grid(row=0, column=0, pady=(10, 20), sticky='w')
    add_reader_btn = tk.Button(button_frame, text='+', font=('Arial', 20, 'bold'), width=3, height=1, command=add_reader)
    add_reader_btn.grid(row=0, column=1, padx=20, pady=(10, 20))

    writer_label = tk.Label(button_frame, text="Writer", font=('Arial', 20, 'bold'), fg='white', bg='#F0BE6F')
    writer_label.grid(row=1, column=0, pady=(30, 10), sticky='w')
    add_writer_btn = tk.Button(button_frame, text='+', font=('Arial', 20, 'bold'), width=3, height=1, command=add_writer)
    add_writer_btn.grid(row=1, column=1, padx=20, pady=(30, 10))

    # Return Button
    return_btn = tk.Button(root, text="← Return", font=('Arial', 16), command=root.destroy,
                           bg='white', fg='black', bd=2, relief='ridge')
    return_btn.place(x=20, y=20)

    update_buttons()
    root.mainloop()

# Run only if standalone
if __name__ == "__main__":
    main()
