#!/usr/bin/python3
"""Unit tests for the City class."""
import json
import os
import time
import unittest
from datetime import datetime

import models
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.city import City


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


class CityTestCase(unittest.TestCase):
    """Resets the storage before and after each test."""

    def setUp(self):
        """Empty the stored objects and remove file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Empty the stored objects and remove file.json."""
        self.setUp()


class TestCityDocs(unittest.TestCase):
    """Checks the documentation of the city module."""

    def test_module_doc(self):
        """The module has a docstring."""
        self.assertTrue(len(models.city.__doc__) > 5)

    def test_class_doc(self):
        """The class has a docstring."""
        self.assertTrue(len(City.__doc__) > 10)


class TestCityAttributes(CityTestCase):
    """Tests the class attributes of City."""

    def test_is_subclass(self):
        """City inherits from BaseModel."""
        self.assertTrue(issubclass(City, BaseModel))
        self.assertIsInstance(City(), BaseModel)

    def test_state_id(self):
        """state_id is a str class attribute set to an empty string."""
        self.assertIn("state_id", City.__dict__)
        self.assertIsInstance(City.state_id, str)
        self.assertEqual(City.state_id, "")
        self.assertNotIn("state_id", City().__dict__)

    def test_name(self):
        """name is a str class attribute set to an empty string."""
        self.assertIn("name", City.__dict__)
        self.assertIsInstance(City.name, str)
        self.assertEqual(City.name, "")
        self.assertNotIn("name", City().__dict__)


class TestCityInit(CityTestCase):
    """Tests the creation of City instances."""

    def test_id_is_str(self):
        """The id is a string."""
        self.assertIsInstance(City().id, str)

    def test_ids_are_unique(self):
        """Two instances get different ids."""
        self.assertNotEqual(City().id, City().id)

    def test_timestamps_are_datetimes(self):
        """created_at and updated_at are datetimes."""
        obj = City()
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_new_instance_is_stored(self):
        """A new instance is added to storage."""
        obj = City()
        self.assertIs(models.storage.all()["City." + obj.id], obj)

    def test_from_dict(self):
        """An instance rebuilt from to_dict keeps the same values."""
        obj = City()
        new = City(**obj.to_dict())
        self.assertEqual(new.__dict__, obj.__dict__)
        self.assertIsNot(new, obj)

    def test_str_format(self):
        """__str__ prints [City] (<id>) <__dict__>."""
        obj = City()
        self.assertEqual(str(obj),
                         "[City] ({}) {}".format(obj.id, obj.__dict__))


class TestCityMethods(CityTestCase):
    """Tests save and to_dict on City."""

    def test_save_updates_updated_at(self):
        """save moves updated_at forward."""
        obj = City()
        before = obj.updated_at
        time.sleep(0.01)
        obj.save()
        self.assertGreater(obj.updated_at, before)

    def test_save_writes_file(self):
        """save writes the instance to file.json."""
        obj = City()
        obj.save()
        with open("file.json") as file:
            self.assertIn("City." + obj.id, json.load(file))

    def test_to_dict(self):
        """to_dict adds __class__ and converts the datetimes."""
        obj = City()
        data = obj.to_dict()
        self.assertEqual(data["__class__"], "City")
        self.assertEqual(data["created_at"], obj.created_at.isoformat())
        self.assertEqual(data["updated_at"], obj.updated_at.isoformat())

    def test_to_dict_set_attribute(self):
        """An attribute set on the instance appears in to_dict."""
        obj = City()
        obj.state_id = "Betty"
        self.assertEqual(obj.to_dict()["state_id"], "Betty")


if __name__ == "__main__":
    unittest.main()
