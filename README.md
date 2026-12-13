# Listy wiazane, kolejka FIFO i stos LIFO


## Opis

Aplikacja prezentuje cztery rodzaje list wiazanych:
- liste jednokierunkowa,
- liste dwukierunkowa,
- liste cykliczna jednokierunkowa,
- liste cykliczna dwukierunkowa,

oraz kolejke FIFO i stos LIFO. Program ma prosty interfejs graficzny wykonany w Tkinterze. Pozwala dodawac, usuwac i wyszukiwac elementy oraz obserwowac polaczenia miedzy wezłami.

## Pliki projektu

- `main.py` - uruchamia aplikacje.
- `structures.py` - zawiera klase Node i cztery klasy list.
- `linear_structures.py` - zawiera kolejke FIFO i stos LIFO.
- `gui.py` - obsluguje okno aplikacji i rysowanie struktur.
- `test_structures.py` - testy automatyczne.

## Wymagania

- Python 3.10 lub nowszy.
- Tkinter.

Projekt nie wymaga instalowania dodatkowych pakietow pip.

## Uruchomienie

Otworz terminal w folderze projektu i wpisz:

```bash
python main.py
```


## Obsluga aplikacji

1. Wybierz strukture z listy u gory okna.
2. Wpisz liczbe calkowita w polu po lewej.
3. Kliknij przycisk z odpowiednia operacja.
4. Aktualny stan struktury i liczba elementow pokaza sie pod rysunkiem.

Operacje dodawania i usuwania z poczatku/konca oraz wyszukiwanie i usuwanie wartosci dotycza list. Dla kolejki dostepne sa `Enqueue`, `Dequeue` i `Peek`, a dla stosu `Push` i `Pop`.

## Zastosowane zasady

- Wszystkie listy korzystaja z klasy `Node`.
- `DoublyLinkedList` dziedziczy po `SinglyLinkedList`.
- `CircularSinglyLinkedList` dziedziczy po `SinglyLinkedList`.
- `CircularDoublyLinkedList` dziedziczy po `DoublyLinkedList`.
- Kolejka i stos przechowuja obiekt `SinglyLinkedList`.
- Przejscie po elementach list cyklicznych jest ograniczone licznikiem elementow, dzieki czemu nie zapetla sie bez konca.

## Testy

Uruchom testy poleceniem:

```bash
python test_structures.py
```

Przykladowe sprawdzane przypadki:

1. Dodanie wartosci `4`, `9`, `2` daje liste `[4, 9, 2]`.
2. Dla listy dwukierunkowej przejscie wstecz daje `[2, 9, 4]`.
3. Kolejka pobiera elementy w kolejnosci `4`, `9`, `2`, a nastepnie zwraca `None`.
4. Stos pobiera elementy w kolejnosci `2`, `9`, `4`, a nastepnie zwraca `None`.
5. Usuwanie z pustej listy zwraca `None`.
6. W listach cyklicznych `tail.next_node` wskazuje na `head`.

## Wykorzystanie AI

- przygotowanie i poprawia interfejsu graficznego w Tkinterze,
- wyjaśnienie działania poszczególnych metod i struktur danych,
- przygotowanie testów sprawdzających poprawność działania programu,
- wyszukiwanie i poprawianie błędów w kodzie.

## Autor

Imie i nazwisko: Paweł Dowgiało
