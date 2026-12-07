#!/usr/bin/python3
"""Unit tests for the Amenity class."""
import json
import os
import time
import unittest
from datetime import datetime

import models
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.amenity import Amenity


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


class AmenityTestCase(unittest.TestCase):
    """Resets the storage before and after each test."""

    def setUp(self):
        """Empty the stored objects and remove file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Empty the stored objects and remove file.json."""
        self.setUp()


class TestAmenityDocs(unittest.TestCase):
    """Checks the documentation of the amenity module."""

    def test_module_doc(self):
        """The module has a docstring."""
        self.assertTrue(len(models.amenity.__doc__) > 5)

    def test_class_doc(self):
        """The class has a docstring."""
        self.assertTrue(len(Amenity.__doc__) > 10)


class TestAmenityAttributes(AmenityTestCase):
    """Tests the class attributes of Amenity."""

    def test_is_subclass(self):
        """Amenity inherits from BaseModel."""
        self.assertTrue(issubclass(Amenity, BaseModel))
        self.assertIsInstance(Amenity(), BaseModel)

    def test_name(self):
        """name is a str class attribute set to an empty string."""
        self.assertIn("name", Amenity.__dict__)
        self.assertIsInstance(Amenity.name, str)
        self.assertEqual(Amenity.name, "")
        self.assertNotIn("name", Amenity().__dict__)


class TestAmenityInit(AmenityTestCase):
    """Tests the creation of Amenity instances."""

    def test_id_is_str(self):
        """The id is a string."""
        self.assertIsInstance(Amenity().id, str)

    def test_ids_are_unique(self):
        """Two instances get different ids."""
        self.assertNotEqual(Amenity().id, Amenity().id)

    def test_timestamps_are_datetimes(self):
        """created_at and updated_at are datetimes."""
        obj = Amenity()
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_new_instance_is_stored(self):
        """A new instance is added to storage."""
        obj = Amenity()
        self.assertIs(models.storage.all()["Amenity." + obj.id], obj)

    def test_from_dict(self):
        """An instance rebuilt from to_dict keeps the same values."""
        obj = Amenity()
        new = Amenity(**obj.to_dict())
        self.assertEqual(new.__dict__, obj.__dict__)
        self.assertIsNot(new, obj)

    def test_str_format(self):
        """__str__ prints [Amenity] (<id>) <__dict__>."""
        obj = Amenity()
        self.assertEqual(str(obj),
                         "[Amenity] ({}) {}".format(obj.id, obj.__dict__))


class TestAmenityMethods(AmenityTestCase):
    """Tests save and to_dict on Amenity."""

    def test_save_updates_updated_at(self):
        """save moves updated_at forward."""
        obj = Amenity()
        before = obj.updated_at
        time.sleep(0.01)
        obj.save()
        self.assertGreater(obj.updated_at, before)

    def test_save_writes_file(self):
        """save writes the instance to file.json."""
        obj = Amenity()
        obj.save()
        with open("file.json") as file:
            self.assertIn("Amenity." + obj.id, json.load(file))

    def test_to_dict(self):
        """to_dict adds __class__ and converts the datetimes."""
        obj = Amenity()
        data = obj.to_dict()
        self.assertEqual(data["__class__"], "Amenity")
        self.assertEqual(data["created_at"], obj.created_at.isoformat())
        self.assertEqual(data["updated_at"], obj.updated_at.isoformat())

    def test_to_dict_set_attribute(self):
        """An attribute set on the instance appears in to_dict."""
        obj = Amenity()
        obj.name = "Betty"
        self.assertEqual(obj.to_dict()["name"], "Betty")


if __name__ == "__main__":
    unittest.main()
