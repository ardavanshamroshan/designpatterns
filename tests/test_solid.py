"""One contract check for each of the five teaching examples."""
import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from solid.dependency_inversion.main import Person, Relationships
from solid.interface_segregation.main import PrinterImpl
from solid.liskov.main import Rectangle, Square
from solid.open_closed.main import (
    AndSpecification, BetterFilter, Color, ColorSpecification, Product,
    Size, SizeSpecification,
)
from solid.single_responsibility.main import Journal, PersistenceManager


class SolidExamples(unittest.TestCase):
    def test_journal_persistence_is_separate(self):
        journal = Journal()
        journal.add_entry("First")
        with TemporaryDirectory() as folder:
            target = Path(folder) / "journal.txt"
            PersistenceManager.save_to_file(journal, str(target))
            self.assertEqual(target.read_text(), "0: First")

    def test_combine_specifications_without_changing_filter(self):
        apple = Product("Apple", Color.GREEN, Size.SMALL)
        tree = Product("Tree", Color.GREEN, Size.LARGE)
        rule = AndSpecification(ColorSpecification(Color.GREEN), SizeSpecification(Size.LARGE))
        self.assertEqual(BetterFilter().filter([apple, tree], rule), [tree])

    def test_square_demonstrates_broken_rectangle_contract(self):
        rectangle, square = Rectangle(5, 2), Square(5)
        rectangle.height = square.height = 10
        self.assertEqual(rectangle.area, 50)
        self.assertEqual(square.area, 100)

    def test_print_only_client_needs_no_scanner(self):
        printer = PrinterImpl()
        with redirect_stdout(io.StringIO()) as output:
            printer.print("receipt")
        self.assertEqual(output.getvalue().strip(), "receipt")
        self.assertFalse(hasattr(printer, "scan"))

    def test_find_children_through_public_query(self):
        family = Relationships()
        family.add_parent_and_child(Person("Sam"), Person("Kim"))
        self.assertEqual(family.find_all_children_of("Sam"), ["Kim"])
        self.assertEqual(family.find_all_children_of("Kim"), [])
