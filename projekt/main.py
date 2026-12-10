import classes
import tkinter as tk

window = tk.Tk()
window.title("Listy kierunkowe")
window.geometry("1600x800")
window.bind("<Escape>",exit)

button_list = []

canvas = tk.Canvas(window, width=600, height=300)
canvas.pack()


first_el_label = tk.Label(window,text="Pierwszy element : ")
last_el_label = tk.Label(window,text="Ostatni element : ")
size_label = tk.Label(window,text="Liczba elementów : ")
last_operation_label = tk.Label(window,text="Ostatnia operacja : ")
find_el_label = tk.Label(window,text="")
first_el_label.pack()
last_el_label.pack()
size_label.pack()
find_el_label.pack()
last_operation_label.pack()

entry = tk.Entry(window)
entry.pack()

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

def create_buttons(parent, buttons):
    for text, command in buttons:
        button = tk.Button(
            parent,
            text=text,
            command=command
        )
        button.pack(side="left", padx=5, pady=5)
        button_list.append(button)

def add_at_beginning():
    value = int(entry.get())
    current_structure.add_at_beginning(value)
    update_display()

def add_at_end():
    value = int(entry.get())
    current_structure.add_at_end(value)
    update_display()

def remove_beginning():
    current_structure.remove_at_beginning()
    update_display()

def remove_end():
    current_structure.remove_at_end()
    update_display()

def find():
    value = int(entry.get())
    current_structure.find(value)

def update_display():
    entry.delete(0,tk.END)
    for widget in canvas.winfo_children():
        widget.destroy()
    current = current_structure.head
    size_label.config(text=f"Liczba elementów : {current_structure.count_elements()}")
    first_el_label.config(text=f"Pierwszy element : ")
    last_el_label.config(text=f"Ostatni element : ")
    if current is not None:
        first_el_label.config(text=f"Pierwszy element : {current.value}")
    if isinstance(current, classes.CircularDoublyLinkedList):
        draw_list(current, True, True)
    elif isinstance(current, classes.CircularSinglyLinkedList):
        draw_list(current, True, False)

    elif isinstance(current, classes.DoublyLinkedList):
        draw_list(current, False, True)
    else:
        draw_list(current, False, False)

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
    x = 30
    y = 100
    positions = []
    for node in nodes:
        canvas.create_rectangle(
            x, y, x + 60, y + 40
        )
        canvas.create_text(
            x + 30, y + 20,
            text=str(node.value)
        )
        positions.append(x)
        x += 100
    for i in range(len(nodes) - 1):
        x1 = positions[i]
        x2 = positions[i + 1]

        canvas.create_line(
            x1 + 60, y + 12,
            x2, y + 12,
            arrow=tk.LAST,
            width=2
        )
        if is_doubly:
            canvas.create_line(
                x2, y + 28,
                x1 + 60, y + 28,
                arrow=tk.LAST,
                width=2
            )

    if is_circular and len(nodes) > 1:
        first_x = positions[0]
        last_x = positions[-1]

        canvas.create_line(
            last_x + 30, y + 40,
            last_x + 30, y + 75,
            first_x + 30, y + 75,
            first_x + 30, y + 40,
            arrow=tk.LAST,
            width=2
        )
        if is_doubly:
            canvas.create_line(
                first_x + 30, y,
                first_x + 30, y - 35,
                last_x + 30, y - 35,
                last_x + 30, y,
                arrow=tk.LAST,
                width=2
            )
    last_el_label.config(
        text=f"Ostatni element: {nodes[-1].value}"
    )

def choose_option(value):
    global current_structure
    current_structure = structures[value]
    hide_buttons()
    match value:
        case "Lista jednokierunkowa":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
        case "Lista dwukierunkowa":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
        case "Lista cykliczna jednokierunkowa":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
        case "Lista cykliczna dwukierunkowa":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
        case "FIFO":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
        case "LIFO":
            create_buttons(window,[["Dodaj na początek",add_at_beginning],["Dodaj na koniec",add_at_end],
                                   ["Usuń z początku",remove_beginning],["Usuń z końca",remove_end],["Znajdź element",find]])
    update_display()
selected = tk.StringVar()
selected.set(options[0])
choose_option(selected.get())
option_menu = tk.OptionMenu(window, selected, *options,command=choose_option)
option_menu.pack()
window.mainloop()