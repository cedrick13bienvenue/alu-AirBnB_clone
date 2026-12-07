#!/usr/bin/python3
"""Unit tests for the State class."""
import json
import os
import time
import unittest
from datetime import datetime

import models
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.state import State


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


class StateTestCase(unittest.TestCase):
    """Resets the storage before and after each test."""

    def setUp(self):
        """Empty the stored objects and remove file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Empty the stored objects and remove file.json."""
        self.setUp()


class TestStateDocs(unittest.TestCase):
    """Checks the documentation of the state module."""

    def test_module_doc(self):
        """The module has a docstring."""
        self.assertTrue(len(models.state.__doc__) > 5)

    def test_class_doc(self):
        """The class has a docstring."""
        self.assertTrue(len(State.__doc__) > 10)


class TestStateAttributes(StateTestCase):
    """Tests the class attributes of State."""

    def test_is_subclass(self):
        """State inherits from BaseModel."""
        self.assertTrue(issubclass(State, BaseModel))
        self.assertIsInstance(State(), BaseModel)

    def test_name(self):
        """name is a str class attribute set to an empty string."""
        self.assertIn("name", State.__dict__)
        self.assertIsInstance(State.name, str)
        self.assertEqual(State.name, "")
        self.assertNotIn("name", State().__dict__)


class TestStateInit(StateTestCase):
    """Tests the creation of State instances."""

    def test_id_is_str(self):
        """The id is a string."""
        self.assertIsInstance(State().id, str)

    def test_ids_are_unique(self):
        """Two instances get different ids."""
        self.assertNotEqual(State().id, State().id)

    def test_timestamps_are_datetimes(self):
        """created_at and updated_at are datetimes."""
        obj = State()
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_new_instance_is_stored(self):
        """A new instance is added to storage."""
        obj = State()
        self.assertIs(models.storage.all()["State." + obj.id], obj)

    def test_from_dict(self):
        """An instance rebuilt from to_dict keeps the same values."""
        obj = State()
        new = State(**obj.to_dict())
        self.assertEqual(new.__dict__, obj.__dict__)
        self.assertIsNot(new, obj)

    def test_str_format(self):
        """__str__ prints [State] (<id>) <__dict__>."""
        obj = State()
        self.assertEqual(str(obj),
                         "[State] ({}) {}".format(obj.id, obj.__dict__))


class TestStateMethods(StateTestCase):
    """Tests save and to_dict on State."""

    def test_save_updates_updated_at(self):
        """save moves updated_at forward."""
        obj = State()
        before = obj.updated_at
        time.sleep(0.01)
        obj.save()
        self.assertGreater(obj.updated_at, before)

    def test_save_writes_file(self):
        """save writes the instance to file.json."""
        obj = State()
        obj.save()
        with open("file.json") as file:
            self.assertIn("State." + obj.id, json.load(file))

    def test_to_dict(self):
        """to_dict adds __class__ and converts the datetimes."""
        obj = State()
        data = obj.to_dict()
        self.assertEqual(data["__class__"], "State")
        self.assertEqual(data["created_at"], obj.created_at.isoformat())
        self.assertEqual(data["updated_at"], obj.updated_at.isoformat())

    def test_to_dict_set_attribute(self):
        """An attribute set on the instance appears in to_dict."""
        obj = State()
        obj.name = "Betty"
        self.assertEqual(obj.to_dict()["name"], "Betty")


if __name__ == "__main__":
    unittest.main()
