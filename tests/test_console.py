#!/usr/bin/python3
"""Unit tests for the HBNBCommand console."""
import os
import unittest
from io import StringIO
from unittest.mock import patch

import console
from console import HBNBCommand
from models import storage
from models.engine.file_storage import FileStorage

CLASS_NAMES = ["BaseModel", "User", "State", "City", "Amenity", "Place",
               "Review"]


def setUpModule():
    """Move an existing file.json aside before the tests run."""
    if os.path.exists("file.json"):
        os.rename("file.json", "file.json.bak")


def tearDownModule():
    """Remove the test file.json and restore the original one."""
    if os.path.exists("file.json"):
        os.remove("file.json")
    if os.path.exists("file.json.bak"):
        os.rename("file.json.bak", "file.json")


def run(command):
    """Run one console command and return what it printed."""
    with patch("sys.stdout", new=StringIO()) as output:
        HBNBCommand().onecmd(command)
    return output.getvalue().strip()


class ConsoleTestCase(unittest.TestCase):
    """Resets the storage before and after each test."""

    def setUp(self):
        """Empty the stored objects and remove file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Empty the stored objects and remove file.json."""
        self.setUp()


class TestConsoleDocs(unittest.TestCase):
    """Checks the documentation of the console module."""

    def test_module_doc(self):
        """The module has a docstring."""
        self.assertTrue(len(console.__doc__) > 10)

    def test_class_doc(self):
        """The class has a docstring."""
        self.assertTrue(len(HBNBCommand.__doc__) > 10)

    def test_commands_doc(self):
        """Every command has a docstring."""
        for name in ("quit", "EOF", "create", "show", "destroy", "all",
                     "update"):
            self.assertTrue(len(getattr(HBNBCommand,
                                        "do_" + name).__doc__) > 10)


class TestConsoleBasics(ConsoleTestCase):
    """Tests the prompt, help, quit, EOF and empty lines."""

    def test_prompt(self):
        """The prompt is (hbnb) followed by a space."""
        self.assertEqual(HBNBCommand.prompt, "(hbnb) ")

    def test_empty_line(self):
        """An empty line prints nothing."""
        self.assertEqual(run(""), "")
        self.assertEqual(run("   "), "")

    def test_quit(self):
        """quit stops the interpreter."""
        self.assertTrue(HBNBCommand().onecmd("quit"))

    def test_eof(self):
        """EOF stops the interpreter."""
        with patch("sys.stdout", new=StringIO()):
            self.assertTrue(HBNBCommand().onecmd("EOF"))

    def test_help(self):
        """help lists the documented commands."""
        output = run("help")
        for name in ("EOF", "help", "quit", "create", "show", "destroy",
                     "all", "update"):
            self.assertIn(name, output)

    def test_help_quit(self):
        """help quit prints the quit documentation."""
        self.assertEqual(run("help quit"), "Quit command to exit the program")

    def test_unknown_command(self):
        """An unknown command prints the default message."""
        self.assertEqual(run("hello"), "*** Unknown syntax: hello")


class TestConsoleCreate(ConsoleTestCase):
    """Tests the create command."""

    def test_missing_class(self):
        """create without a class name prints an error."""
        self.assertEqual(run("create"), "** class name missing **")

    def test_unknown_class(self):
        """create with an unknown class prints an error."""
        self.assertEqual(run("create MyModel"), "** class doesn't exist **")

    def test_create_every_class(self):
        """create makes, saves and prints the id of each class."""
        for name in CLASS_NAMES:
            obj_id = run("create " + name)
            self.assertIn("{}.{}".format(name, obj_id), storage.all())
        with open("file.json") as file:
            self.assertIn(obj_id, file.read())


class TestConsoleShow(ConsoleTestCase):
    """Tests the show command."""

    def test_errors(self):
        """show prints each error in order."""
        self.assertEqual(run("show"), "** class name missing **")
        self.assertEqual(run("show MyModel"), "** class doesn't exist **")
        self.assertEqual(run("show BaseModel"), "** instance id missing **")
        self.assertEqual(run("show BaseModel 121212"),
                         "** no instance found **")

    def test_show_every_class(self):
        """show prints the string of the instance."""
        for name in CLASS_NAMES:
            obj_id = run("create " + name)
            obj = storage.all()["{}.{}".format(name, obj_id)]
            self.assertEqual(run("show {} {}".format(name, obj_id)),
                             str(obj))

    def test_show_wrong_class(self):
        """show with the id of another class finds nothing."""
        obj_id = run("create User")
        self.assertEqual(run("show BaseModel " + obj_id),
                         "** no instance found **")


class TestConsoleDestroy(ConsoleTestCase):
    """Tests the destroy command."""

    def test_errors(self):
        """destroy prints each error in order."""
        self.assertEqual(run("destroy"), "** class name missing **")
        self.assertEqual(run("destroy MyModel"),
                         "** class doesn't exist **")
        self.assertEqual(run("destroy BaseModel"),
                         "** instance id missing **")
        self.assertEqual(run("destroy BaseModel 121212"),
                         "** no instance found **")

    def test_destroy_every_class(self):
        """destroy removes the instance and saves the change."""
        for name in CLASS_NAMES:
            obj_id = run("create " + name)
            self.assertEqual(run("destroy {} {}".format(name, obj_id)), "")
            self.assertNotIn("{}.{}".format(name, obj_id), storage.all())
            with open("file.json") as file:
                self.assertNotIn(obj_id, file.read())
            self.assertEqual(run("show {} {}".format(name, obj_id)),
                             "** no instance found **")


class TestConsoleAll(ConsoleTestCase):
    """Tests the all command."""

    def test_unknown_class(self):
        """all with an unknown class prints an error."""
        self.assertEqual(run("all MyModel"), "** class doesn't exist **")

    def test_empty(self):
        """all prints an empty list when nothing exists."""
        self.assertEqual(run("all"), "[]")

    def test_all(self):
        """all prints every instance as a list of strings."""
        user_id = run("create User")
        place_id = run("create Place")
        output = run("all")
        self.assertTrue(output.startswith('["[') and output.endswith(']'))
        self.assertIn(user_id, output)
        self.assertIn(place_id, output)

    def test_all_by_class(self):
        """all <class name> prints only that class."""
        user_id = run("create User")
        place_id = run("create Place")
        output = run("all User")
        self.assertIn(user_id, output)
        self.assertNotIn(place_id, output)
        self.assertEqual(output, str([str(storage.all()["User." + user_id])]))


class TestConsoleUpdate(ConsoleTestCase):
    """Tests the update command."""

    def test_errors(self):
        """update prints each error in order."""
        self.assertEqual(run("update"), "** class name missing **")
        self.assertEqual(run("update MyModel"), "** class doesn't exist **")
        self.assertEqual(run("update BaseModel"),
                         "** instance id missing **")
        self.assertEqual(run("update BaseModel 121212"),
                         "** no instance found **")
        obj_id = run("create BaseModel")
        self.assertEqual(run("update BaseModel " + obj_id),
                         "** attribute name missing **")
        self.assertEqual(run("update BaseModel {} first_name".format(obj_id)),
                         "** value missing **")

    def test_update_string(self):
        """update sets a quoted string and saves it."""
        obj_id = run("create BaseModel")
        obj = storage.all()["BaseModel." + obj_id]
        before = obj.updated_at
        self.assertEqual(
            run('update BaseModel {} first_name "Betty"'.format(obj_id)), "")
        self.assertEqual(obj.first_name, "Betty")
        self.assertGreater(obj.updated_at, before)
        with open("file.json") as file:
            self.assertIn('"first_name": "Betty"', file.read())

    def test_update_string_with_space(self):
        """A quoted value can hold spaces."""
        obj_id = run("create User")
        run('update User {} email "my mail@x.com"'.format(obj_id))
        self.assertEqual(storage.all()["User." + obj_id].email,
                         "my mail@x.com")

    def test_update_casts_to_attribute_type(self):
        """The value is cast to the type of the class attribute."""
        obj_id = run("create Place")
        obj = storage.all()["Place." + obj_id]
        run('update Place {} number_rooms "4"'.format(obj_id))
        run('update Place {} latitude "37.77"'.format(obj_id))
        run('update Place {} name "42"'.format(obj_id))
        self.assertEqual(obj.number_rooms, 4)
        self.assertEqual(obj.latitude, 37.77)
        self.assertEqual(obj.name, "42")

    def test_update_new_number_attribute(self):
        """A new attribute holding a number is stored as a number."""
        obj_id = run("create BaseModel")
        obj = storage.all()["BaseModel." + obj_id]
        run("update BaseModel {} my_number 89".format(obj_id))
        run("update BaseModel {} ratio 0.5".format(obj_id))
        self.assertEqual(obj.my_number, 89)
        self.assertEqual(obj.ratio, 0.5)

    def test_update_extra_arguments(self):
        """Only the first attribute and value are used."""
        obj_id = run("create User")
        run('update User {} email "a@b.com" first_name "Betty"'
            .format(obj_id))
        obj = storage.all()["User." + obj_id]
        self.assertEqual(obj.email, "a@b.com")
        self.assertNotIn("first_name", obj.__dict__)


if __name__ == "__main__":
    unittest.main()
