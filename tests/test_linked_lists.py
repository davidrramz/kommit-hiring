import unittest
from src.linked_list import LinkedList


class TestDoublyLinkedList(unittest.TestCase):

    def setUp(self):
        self.list = LinkedList()

    # -------------------------
    # Inicialización
    # -------------------------
    def test_empty_list(self):
        self.assertIsNone(self.list.head)
        self.assertIsNone(self.list.tail)
        self.assertEqual(self.list.size(), 0)

    # -------------------------
    # Insert Head
    # -------------------------
    def test_insert_head_single(self):
        self.list.insert_head(10)

        self.assertEqual(self.list.head.data, 10)
        self.assertEqual(self.list.tail.data, 10)
        self.assertEqual(self.list.size(), 1)

    def test_insert_head_multiple(self):
        self.list.insert_head(1)
        self.list.insert_head(2)
        self.list.insert_head(3)

        self.assertEqual(self.list.head.data, 3)
        self.assertEqual(self.list.head.next.data, 2)
        self.assertEqual(self.list.tail.data, 1)
        self.assertEqual(self.list.size(), 3)

    # -------------------------
    # Insert Tail
    # -------------------------
    def test_insert_tail_multiple(self):
        self.list.insert_tail(1)
        self.list.insert_tail(2)
        self.list.insert_tail(3)

        self.assertEqual(self.list.head.data, 1)
        self.assertEqual(self.list.tail.data, 3)
        self.assertEqual(self.list.size(), 3)

    # -------------------------
    # Search
    # -------------------------
    def test_search_existing_element(self):
        self.list.insert_tail(1)
        self.list.insert_tail(2)
        self.list.insert_tail(3)

        self.assertEqual(self.list.search_element(2), 1)

    def test_search_non_existing_element(self):
        self.list.insert_tail(1)
        self.list.insert_tail(2)

        self.assertEqual(self.list.search_element(5), -1)

    # -------------------------
    # Remove by index
    # -------------------------
    def test_remove_head(self):
        self.list.insert_tail(1)
        self.list.insert_tail(2)
        self.list.insert_tail(3)

        self.list.remove_by_index(0)

        self.assertEqual(self.list.head.data, 2)
        self.assertEqual(self.list.size(), 2)

    def test_remove_tail(self):
        self.list.insert_tail(1)
        self.list.insert_tail(2)
        self.list.insert_tail(3)

        self.list.remove_by_index(2)

        self.assertEqual(self.list.tail.data, 2)
        self.assertEqual(self.list.size(), 2)

    def test_remove_middle(self):
        self.list.insert_tail(1)
        self.list.insert_tail(2)
        self.list.insert_tail(3)

        self.list.remove_by_index(1)

        self.assertEqual(self.list.head.next.data, 3)
        self.assertEqual(self.list.size(), 2)

    def test_remove_invalid_index(self):
        self.list.insert_tail(1)
        self.list.remove_by_index(5)

        self.assertEqual(self.list.size(), 1)

    # -------------------------
    # Remove duplicates
    # -------------------------
    def test_remove_duplicates(self):
        self.list.insert_tail(1)
        self.list.insert_tail(2)
        self.list.insert_tail(2)
        self.list.insert_tail(3)
        self.list.insert_tail(1)

        self.list.remove_duplicates()

        self.assertEqual(self.list.size(), 3)
        self.assertEqual(self.list.search_element(1), 0)
        self.assertEqual(self.list.search_element(2), 1)
        self.assertEqual(self.list.search_element(3), 2)

    # -------------------------
    # Pointer integrity
    # -------------------------
    def test_previous_pointers(self):
        self.list.insert_tail(1)
        self.list.insert_tail(2)
        self.list.insert_tail(3)

        self.assertIsNone(self.list.head.previous)
        self.assertEqual(self.list.tail.previous.data, 2)


if __name__ == "__main__":
    unittest.main()