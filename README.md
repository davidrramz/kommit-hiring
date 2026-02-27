# Instructions
- Clone the repository
- Create a branch called `technical-challenge` were you will be adding all your work.
- Update readme with an `Execution Instructions` section explaining how to run/test you implementation.

# Challenge
### Doubly Linked lists

A doubly linked list is a data structure consisting of nodes, where each node contains data, a reference to the next node in the sequence, and a reference to the previous node.

**Example:**
```
      head
       |
       v
+------+------+     +------+------+     +------+------+     +------+------+     +------+------+     +------+------+      +------+------+
| prev | data |     | prev | data |     | prev | data |     | prev | data |     | prev | data |     | prev | data |      | prev | data |
|  -   |  10  | <---|  10  |  20  | <---|  20  |  30  | <---|  30  |  10  | <---|  10  |  15  | <---|  15  |  20  | <--- |  20  |  20  | <- tail
| next |      |---> | next |      |---> | next |      |---> | next |      |---> | next |      |---> | next |      | ---> | next |      |
|  20  |      |     |  30  |      |     |  10  |      |     |  15  |      |     |  20  |      |     |  20  |      |      |  -   |      |
+------+------+     +------+------+     +------+------+     +------+------+     +------+------+     +------+------+      +------+------+
                                                                   ^                                       ^                    ^
                                                            DUPLICATE OF 10                                |- DUPLICATES OF 20 -|
```

Your task is to implement a doubly linked list from scratch, supporting the following operations:
- Insert head
- Insert tail
- Remove an element (By index or value, your choice)
- Remove all duplicate nodes ensuring a single occurrence of each value is kept
- Search for an element, returning it's index if found
- Size of the list

Your code must be implemented to be as performant as possible. Additionally, be sure to include an example that tests your implementation.

# Additional details
- You can resolve the challenge using the programming language of your preference.

- You have 1 hour to complete the challenge.

- After finishing, upload the changes in a Pull Request, assign it to yourself and ensure you request review from any of the invited collaborators to your repository.


**Good luck :)**


# Doubly Linked List Implementation

Implementación de una **Doubly Linked List (Lista Doblemente Enlazada)** en Python.

Incluye:

- Inserción en head
- Inserción en tail
- Eliminación por índice
- Eliminación de duplicados
- Búsqueda de elementos
- Cálculo de tamaño
- Suite de pruebas unitarias
- Ejecución interactiva desde terminal

---

## 📦 Requisitos

- Python 3.8+

Verificar versión:

```bash
python3 --version
```

---

## ▶ Ejecutar las pruebas unitarias

Desde la raíz del proyecto:

```bash
python3 -m unittest discover -s tests
```

Si todo está correcto deberías ver:

```
Ran X tests in Xs
OK
```

---

## 🧪 Ejecutar un archivo de prueba específico

```bash
python3 -m unittest tests/test_linked_lists.py
```

---

## 💻 Uso interactivo desde la terminal

Puedes interactuar con la lista directamente usando Python:

```bash
python3
```

Luego:

```python
from src.linked_list import LinkedList

dll = LinkedList()

dll.insert_head(3)
dll.insert_head(1)
dll.insert_tail(5)
dll.insert_tail(5)

dll.display()
# 1 <-> 3 <-> 5 <-> 5 <-> None

print("Size:", dll.size())
print("Index of 5:", dll.search_element(5))

dll.remove_duplicates()
dll.display()
# 1 <-> 3 <-> 5 <-> None
```

---

## 🏗 Estructura del Proyecto

```
.
├── src/
│   └── linked_list.py
├── tests/
│   └── test_linked_lists.py
└── README.md
```

---

## 🧠 Complejidad Temporal

| Operación            | Complejidad |
|----------------------|-------------|
| insert_head          | O(1)        |
| insert_tail          | O(1)        |
| search_element       | O(n)        |
| remove_by_index      | O(n)        |
| remove_duplicates    | O(n)        |
| size                 | O(n)        |

---

## 📌 Notas

- Implementación sin librerías externas.
- Se mantiene referencia a `head` y `tail`.
- La lista soporta valores duplicados (hasta que se llamé `remove_duplicates()`).

---

## 👨‍💻 Autor

David