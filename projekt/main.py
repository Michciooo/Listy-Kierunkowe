import classes
import tkinter as tk
import random

window = tk.Tk()
window.title("Listy kierunkowe")
window.geometry("1200x800")
window.bind("<Escape>",exit)

button_list = []
canvas = tk.Canvas(window, width=600, height=300)

scrollbar = tk.Scrollbar(
    window,
    orient="vertical",
    command=canvas.yview
)

canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")
scrollbar = tk.Scrollbar(
    window,
    orient="vertical",
    command=canvas.yview
)
scrollable_frame = tk.Frame(canvas)
scrollable_frame.bind(
    "<Configure>",
    lambda event: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)
canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="nw"
)
canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

is_checked = tk.BooleanVar()

random_checkbox = tk.Checkbutton(text="Uciekajace przyciski",variable=is_checked)
random_checkbox.pack(side="left",anchor="n")

error_label = tk.Label(window,fg="orange",font=20)
first_el_label = tk.Label(window,text="Pierwszy element : ",font=20)
last_el_label = tk.Label(window,text="Ostatni element : ",font=20)
size_label = tk.Label(window,text="Liczba elementów : ",font=20)
last_operation_label = tk.Label(window,text="Ostatnia operacja : ",font=20)
find_el_label = tk.Label(window,text="Czy znaleziono : ",font=20)
error_label.pack()
first_el_label.pack(side="top")
last_el_label.pack(side="top")
size_label.pack(side="top")
find_el_label.pack(side="top")
last_operation_label.pack(side="top")

entry = tk.Entry(window)
entry.pack()

def validate_entry_value():
    try:
        value = int(entry.get())
        return value
    except ValueError:
        entry.delete(0,tk.END)
        error_label.config(text="Podano zły typ danych")


options = ["Lista jednokierunkowa", "Lista dwukierunkowa", "Lista cykliczna jednokierunkowa" 
           , "Lista cykliczna dwukierunkowa" , "FIFO", "LIFO"]

structures = {
    "Lista jednokierunkowa": classes.SinglyLinkedList(),
    "Lista dwukierunkowa": classes.DoublyLinkedList(),
    "Lista cykliczna jednokierunkowa": classes.CircularSinglyLinkedList(),
    "Lista cykliczna dwukierunkowa": classes.CircularDoublyLinkedList(),
    "FIFO": classes.QueueFIFO(),
    "LIFO": classes.StackLIFO()
}

current_structure = None

def hide_buttons():
    for button in button_list:
        button.destroy()
def btn_on_hover(event):
    btn = event.widget
    parent = btn.master
    max_x = parent.winfo_width() - btn.winfo_width() -400
    max_y = parent.winfo_height() - btn.winfo_height() -400
    x = random.randint(0, max(0, max_x))
    y = random.randint(0, max(0, max_y))
    btn.place(x=x, y=y)

def create_buttons(parent, buttons):
    for i, (text, command) in enumerate(buttons):
        button = tk.Button(
            parent,
            text=text,
            font=10,
            command=command
        )
        button.place(x=20 + i * 190, y=20)
        button_list.append(button)
        if is_checked.get():
            button.bind("<Enter>", btn_on_hover)

def add_at_beginning():
    if(validate_entry_value() is None):
        return
    current_structure.add_at_beginning(validate_entry_value())
    update_display()

def add_at_end():
    if(validate_entry_value() is None):
        return
    current_structure.add_at_end(validate_entry_value())
    update_display()

def remove_beginning():
    current_structure.remove_at_beginning()
    update_display()

def remove_end():
    current_structure.remove_at_end()
    update_display()

def dequeue():
    current_structure.dequeue()
    update_display(True)

def enqueue():
    if(validate_entry_value() is None):
        return
    current_structure.enqueue(validate_entry_value())
    update_display(True)

def push():
    if(validate_entry_value() is None):
        return
    current_structure.push(validate_entry_value())
    update_display(True)

def pop():
    current_structure.pop()
    update_display(True)

def find():
    if(validate_entry_value() is None):
        return
    find_el_label.config(text=f"Czy znaleziono : {current_structure.find(validate_entry_value())}")

def update_display(is_special=False):
    entry.delete(0, tk.END)
    canvas.delete("all")
    structure = current_structure.list if is_special else current_structure
    values = structure.to_list()
    error_label.config(text="")
    find_el_label.config(text="Czy znaleziono : ")
    size_label.config(text=f"Liczba elementów: {len(values)}")
    first_el_label.config(
        text=f"Pierwszy element: {values[0] if values else '-'}"
    )
    last_el_label.config(
        text=f"Ostatni element: {values[-1] if values else '-'}"
    )
    current_node = structure.head
    if structure.tail is not None:
        last_el_label.config(
            text=f"Ostatni element: {structure.tail.value}"
        )
    if not is_special and isinstance(structure, classes.CircularDoublyLinkedList):
        draw_list(current_node, True, True)
    elif not is_special and isinstance(structure, classes.CircularSinglyLinkedList):
        draw_list(current_node, True, False)
    elif not is_special and isinstance(structure, classes.DoublyLinkedList):
        draw_list(current_node, False, True)
    else:
        draw_list(current_node, False, False)

def draw_list(current, is_circular=False, is_doubly=False):
    canvas.delete("all")
    if current is None:
        return
    head = current
    nodes = []
    while current is not None:
        nodes.append(current)
        current = current.next_node
        if current is head:
            break

    start_x = 30
    start_y = 50
    x = start_x
    y = start_y

    box_width = 60
    box_height = 40
    spacing_x = 100
    spacing_y = 100
    canvas.update_idletasks()
    canvas_width = canvas.winfo_width()
    elements_per_row = max(
        1,
        (canvas_width - start_x) // spacing_x
    )
    positions = []

    for i, node in enumerate(nodes):
        if i > 0 and i % elements_per_row == 0:
            x = start_x
            y += spacing_y
        canvas.create_rectangle(
            x, y, x + box_width, y + box_height
        )
        canvas.create_text(
            x + box_width // 2,
            y + box_height // 2,
            text=str(node.value)
        )
        positions.append((x, y))
        x += spacing_x
    for i in range(len(nodes) - 1):
        x1, y1 = positions[i]
        x2, y2 = positions[i + 1]
        canvas.create_line(
            x1 + box_width, y1 + 12,
            x2, y2 + 12,
            arrow=tk.LAST,
            width=2
        )
        if is_doubly:
            canvas.create_line(
                x2, y2 + 28,
                x1 + box_width, y1 + 28,
                arrow=tk.LAST,
                width=2
            )
    if is_circular and len(nodes) > 1:
        first_x, first_y = positions[0]
        last_x, last_y = positions[-1]
        canvas.create_line(
            last_x + 30, last_y + box_height,
            last_x + 30, last_y + box_height + 30,
            first_x + 30, last_y + box_height + 30,
            first_x + 30, first_y + box_height,
            arrow=tk.LAST,
            width=2
        )
        if is_doubly:
            canvas.create_line(
                first_x + 30, first_y,
                first_x + 30, first_y - 30,
                last_x + 30, first_y - 30,
                last_x + 30, last_y,
                arrow=tk.LAST,
                width=2
            )
    canvas.configure(scrollregion=canvas.bbox("all"))

def choose_option(value):
    global current_structure
    current_structure = structures[value]
    hide_buttons()
    match value:
        case "Lista jednokierunkowa":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
            update_display()
        case "Lista dwukierunkowa":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
            update_display()
        case "Lista cykliczna jednokierunkowa":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
            update_display()
        case "Lista cykliczna dwukierunkowa":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
            update_display()
        case "FIFO":
            create_buttons(window,[["Dodaj na początek",enqueue],
                                   ["Usuń z początku",dequeue],["Znajdź element",find]])
            update_display(True)
        case "LIFO":
            create_buttons(window,[["Dodaj na koniec",push],
                                   ["Usuń z końca",pop],["Znajdź element",find]])
            update_display(True)
selected = tk.StringVar()
selected.set(options[0])
choose_option(selected.get())
option_menu = tk.OptionMenu(
    window, selected, *options,
    command=choose_option
)
option_menu.pack()
window.mainloop()