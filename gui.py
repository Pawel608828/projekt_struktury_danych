import tkinter as tk
from tkinter import ttk, messagebox

from structures import (
    SinglyLinkedList, DoublyLinkedList,
    CircularSinglyLinkedList, CircularDoublyLinkedList
)
from linear_structures import QueueFIFO, StackLIFO


class DataStructuresApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Listy wiazane, kolejka FIFO i stos LIFO")
        self.root.geometry("900x570")
        self.root.minsize(720, 480)

        self.names = [
            "Lista jednokierunkowa",
            "Lista dwukierunkowa",
            "Lista cykliczna jednokierunkowa",
            "Lista cykliczna dwukierunkowa",
            "Kolejka FIFO",
            "Stos LIFO",
        ]
        self.structures = {
            self.names[0]: SinglyLinkedList(),
            self.names[1]: DoublyLinkedList(),
            self.names[2]: CircularSinglyLinkedList(),
            self.names[3]: CircularDoublyLinkedList(),
            self.names[4]: QueueFIFO(),
            self.names[5]: StackLIFO(),
        }

        self.selected = tk.StringVar(value=self.names[0])
        self.value = tk.StringVar()
        self.status = tk.StringVar(value="Gotowe.")
        self._build_window()
        self.refresh()

    def _build_window(self):
        top = ttk.Frame(self.root, padding=10)
        top.pack(fill="x")
        ttk.Label(top, text="Wybrana struktura:").pack(side="left")
        choice = ttk.Combobox(
            top, textvariable=self.selected, values=self.names,
            state="readonly", width=38
        )
        choice.pack(side="left", padx=8)
        choice.bind("<<ComboboxSelected>>", lambda event: self.refresh())

        main = ttk.Frame(self.root, padding=(10, 0, 10, 10))
        main.pack(fill="both", expand=True)

        controls = ttk.LabelFrame(main, text="Operacje", padding=10)
        controls.pack(side="left", fill="y", padx=(0, 10))

        ttk.Label(controls, text="Liczba calkowita:").pack(anchor="w")
        ttk.Entry(controls, textvariable=self.value, width=20).pack(fill="x", pady=(3, 10))

        actions = [
            ("Dodaj na poczatku", self.add_beginning),
            ("Dodaj na koncu", self.add_end),
            ("Usun z poczatku", self.remove_beginning),
            ("Usun z konca", self.remove_end),
            ("Usun podana wartosc", self.remove_value),
            ("Wyszukaj", self.find_value),
            ("Enqueue / Push", self.enqueue_or_push),
            ("Dequeue / Pop", self.dequeue_or_pop),
            ("Peek (kolejka)", self.peek),
        ]
        for label, command in actions:
            ttk.Button(controls, text=label, command=command).pack(fill="x", pady=3)

        display = ttk.LabelFrame(main, text="Wizualizacja", padding=10)
        display.pack(side="left", fill="both", expand=True)
        self.canvas = tk.Canvas(display, background="white", height=300)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda event: self.draw())

        self.info = ttk.Label(display, text="", justify="left")
        self.info.pack(anchor="w", pady=(8, 0))
        ttk.Label(self.root, textvariable=self.status, relief="sunken", anchor="w").pack(fill="x", side="bottom")

    def current(self):
        return self.structures[self.selected.get()]

    def read_value(self):
        try:
            return int(self.value.get())
        except ValueError:
            messagebox.showerror("Niepoprawne dane", "Wpisz poprawna liczbe calkowita.")
            return None

    def is_list(self):
        return self.selected.get() in self.names[:4]

    def add_beginning(self):
        number = self.read_value()
        if number is None:
            return
        if not self.is_list():
            self.status.set("Ta operacja jest dostepna tylko dla list.")
            return
        self.current().add_at_beginning(number)
        self.done(f"Dodano {number} na poczatku.")

    def add_end(self):
        number = self.read_value()
        if number is None:
            return
        if not self.is_list():
            self.status.set("Ta operacja jest dostepna tylko dla list.")
            return
        self.current().add_at_end(number)
        self.done(f"Dodano {number} na koncu.")

    def remove_beginning(self):
        if not self.is_list():
            self.status.set("Ta operacja jest dostepna tylko dla list.")
            return
        result = self.current().remove_from_beginning()
        self.done(f"Usunieto: {result}" if result is not None else "Struktura jest pusta.")

    def remove_end(self):
        if not self.is_list():
            self.status.set("Ta operacja jest dostepna tylko dla list.")
            return
        result = self.current().remove_from_end()
        self.done(f"Usunieto: {result}" if result is not None else "Struktura jest pusta.")

    def remove_value(self):
        number = self.read_value()
        if number is None:
            return
        if not self.is_list():
            self.status.set("Ta operacja jest dostepna tylko dla list.")
            return
        result = self.current().remove_value(number)
        self.done(f"Usunieto: {result}" if result is not None else "Nie znaleziono wartosci.")

    def find_value(self):
        number = self.read_value()
        if number is None:
            return
        if not self.is_list():
            self.status.set("Wyszukiwanie jest dostepne tylko dla list.")
            return
        result = self.current().find(number)
        self.status.set(f"Znaleziono wartosc {number}." if result else "Nie znaleziono wartosci.")

    def enqueue_or_push(self):
        number = self.read_value()
        if number is None:
            return
        name = self.selected.get()
        if name == self.names[4]:
            self.current().enqueue(number)
        elif name == self.names[5]:
            self.current().push(number)
        else:
            self.status.set("Wybierz kolejke FIFO lub stos LIFO.")
            return
        self.done(f"Dodano {number}.")

    def dequeue_or_pop(self):
        name = self.selected.get()
        if name == self.names[4]:
            result = self.current().dequeue()
        elif name == self.names[5]:
            result = self.current().pop()
        else:
            self.status.set("Wybierz kolejke FIFO lub stos LIFO.")
            return
        self.done(f"Pobrano: {result}" if result is not None else "Struktura jest pusta.")

    def peek(self):
        if self.selected.get() != self.names[4]:
            self.status.set("Peek jest dostepny tylko dla kolejki FIFO.")
            return
        result = self.current().peek()
        self.status.set(f"Pierwszy element: {result}" if result is not None else "Kolejka jest pusta.")

    def done(self, message):
        self.status.set(message)
        self.refresh()

    def refresh(self):
        structure = self.current()
        values = structure.to_list()
        count = structure.count_elements()
        if self.is_list():
            head = structure.head.value if structure.head else "brak"
            tail = structure.tail.value if structure.tail else "brak"
        elif self.selected.get() == self.names[4]:
            head = structure.peek() if count else "brak"
            tail = values[-1] if values else "brak"
        else:
            head = values[0] if values else "brak"
            tail = values[-1] if values else "brak"
        self.info.config(text=f"Elementy: {values}\nLiczba elementow: {count}\nPoczatek / pierwszy: {head}    Koniec / ostatni: {tail}")
        self.draw()

    def draw(self):
        if not hasattr(self, "canvas"):
            return
        self.canvas.delete("all")
        values = self.current().to_list()
        if not values:
            self.canvas.create_text(200, 80, text="Struktura jest pusta", fill="gray", font=("Arial", 12))
            return

        width = max(self.canvas.winfo_width(), 400)
        box_w, box_h, gap = 65, 42, 25
        total = len(values) * box_w + (len(values) - 1) * gap
        if total > width - 30:
            gap = max(5, (width - 30 - len(values) * box_w) // max(1, len(values) - 1))
            total = len(values) * box_w + (len(values) - 1) * gap
        start_x = max(15, (width - total) // 2)
        y = 115
        positions = []
        for i, value in enumerate(values):
            x = start_x + i * (box_w + gap)
            positions.append((x, y))
            self.canvas.create_rectangle(x, y, x + box_w, y + box_h, outline="black", fill="#eeeeee")
            self.canvas.create_text(x + box_w / 2, y + box_h / 2, text=str(value), font=("Arial", 12))
            if i < len(values) - 1:
                self.canvas.create_line(x + box_w, y + box_h / 2, x + box_w + gap - 3, y + box_h / 2, arrow=tk.LAST)
                if self.selected.get() in (self.names[1], self.names[3]):
                    self.canvas.create_line(x + box_w + gap - 3, y + box_h / 2 + 9, x + box_w + 3, y + box_h / 2 + 9, arrow=tk.LAST)
        if self.selected.get() in (self.names[2], self.names[3]) and len(values) > 0:
            first_x = positions[0][0] + box_w / 2
            last_x = positions[-1][0] + box_w / 2
            self.canvas.create_line(last_x, y + box_h, last_x, y + box_h + 35,
                                    first_x, y + box_h + 35, first_x, y + box_h,
                                    arrow=tk.LAST, smooth=True)
        self.canvas.create_text(start_x + box_w / 2, y - 18, text="HEAD / POCZATEK")
        self.canvas.create_text(positions[-1][0] + box_w / 2, y + box_h + 55, text="TAIL / KONIEC")


def run_app():
    root = tk.Tk()
    DataStructuresApp(root)
    root.mainloop()
