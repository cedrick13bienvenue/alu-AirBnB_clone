#!/usr/bin/python3
"""Unit tests for the Place class."""
import json
import os
import time
import unittest
from datetime import datetime

import models
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.place import Place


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


class PlaceTestCase(unittest.TestCase):
    """Resets the storage before and after each test."""

    def setUp(self):
        """Empty the stored objects and remove file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Empty the stored objects and remove file.json."""
        self.setUp()


class TestPlaceDocs(unittest.TestCase):
    """Checks the documentation of the place module."""

    def test_module_doc(self):
        """The module has a docstring."""
        self.assertTrue(len(models.place.__doc__) > 5)

    def test_class_doc(self):
        """The class has a docstring."""
        self.assertTrue(len(Place.__doc__) > 10)


class TestPlaceAttributes(PlaceTestCase):
    """Tests the class attributes of Place."""

    def test_is_subclass(self):
        """Place inherits from BaseModel."""
        self.assertTrue(issubclass(Place, BaseModel))
        self.assertIsInstance(Place(), BaseModel)

    def test_city_id(self):
        """city_id is a str class attribute set to an empty string."""
        self.assertIn("city_id", Place.__dict__)
        self.assertIsInstance(Place.city_id, str)
        self.assertEqual(Place.city_id, "")
        self.assertNotIn("city_id", Place().__dict__)

    def test_user_id(self):
        """user_id is a str class attribute set to an empty string."""
        self.assertIn("user_id", Place.__dict__)
        self.assertIsInstance(Place.user_id, str)
        self.assertEqual(Place.user_id, "")
        self.assertNotIn("user_id", Place().__dict__)

    def test_name(self):
        """name is a str class attribute set to an empty string."""
        self.assertIn("name", Place.__dict__)
        self.assertIsInstance(Place.name, str)
        self.assertEqual(Place.name, "")
        self.assertNotIn("name", Place().__dict__)

    def test_description(self):
        """description is a str class attribute set to an empty string."""
        self.assertIn("description", Place.__dict__)
        self.assertIsInstance(Place.description, str)
        self.assertEqual(Place.description, "")
        self.assertNotIn("description", Place().__dict__)

    def test_number_rooms(self):
        """number_rooms is a int class attribute set to 0."""
        self.assertIn("number_rooms", Place.__dict__)
        self.assertIsInstance(Place.number_rooms, int)
        self.assertEqual(Place.number_rooms, 0)
        self.assertNotIn("number_rooms", Place().__dict__)

    def test_number_bathrooms(self):
        """number_bathrooms is a int class attribute set to 0."""
        self.assertIn("number_bathrooms", Place.__dict__)
        self.assertIsInstance(Place.number_bathrooms, int)
        self.assertEqual(Place.number_bathrooms, 0)
        self.assertNotIn("number_bathrooms", Place().__dict__)

    def test_max_guest(self):
        """max_guest is a int class attribute set to 0."""
        self.assertIn("max_guest", Place.__dict__)
        self.assertIsInstance(Place.max_guest, int)
        self.assertEqual(Place.max_guest, 0)
        self.assertNotIn("max_guest", Place().__dict__)

    def test_price_by_night(self):
        """price_by_night is a int class attribute set to 0."""
        self.assertIn("price_by_night", Place.__dict__)
        self.assertIsInstance(Place.price_by_night, int)
        self.assertEqual(Place.price_by_night, 0)
        self.assertNotIn("price_by_night", Place().__dict__)

    def test_latitude(self):
        """latitude is a float class attribute set to 0.0."""
        self.assertIn("latitude", Place.__dict__)
        self.assertIsInstance(Place.latitude, float)
        self.assertEqual(Place.latitude, 0.0)
        self.assertNotIn("latitude", Place().__dict__)

    def test_longitude(self):
        """longitude is a float class attribute set to 0.0."""
        self.assertIn("longitude", Place.__dict__)
        self.assertIsInstance(Place.longitude, float)
        self.assertEqual(Place.longitude, 0.0)
        self.assertNotIn("longitude", Place().__dict__)

    def test_amenity_ids(self):
        """amenity_ids is a list class attribute set to an empty list."""
        self.assertIn("amenity_ids", Place.__dict__)
        self.assertIsInstance(Place.amenity_ids, list)
        self.assertEqual(Place.amenity_ids, [])
        self.assertNotIn("amenity_ids", Place().__dict__)


class TestPlaceInit(PlaceTestCase):
    """Tests the creation of Place instances."""

    def test_id_is_str(self):
        """The id is a string."""
        self.assertIsInstance(Place().id, str)

    def test_ids_are_unique(self):
        """Two instances get different ids."""
        self.assertNotEqual(Place().id, Place().id)

    def test_timestamps_are_datetimes(self):
        """created_at and updated_at are datetimes."""
        obj = Place()
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_new_instance_is_stored(self):
        """A new instance is added to storage."""
        obj = Place()
        self.assertIs(models.storage.all()["Place." + obj.id], obj)

    def test_from_dict(self):
        """An instance rebuilt from to_dict keeps the same values."""
        obj = Place()
        new = Place(**obj.to_dict())
        self.assertEqual(new.__dict__, obj.__dict__)
        self.assertIsNot(new, obj)

    def test_str_format(self):
        """__str__ prints [Place] (<id>) <__dict__>."""
        obj = Place()
        self.assertEqual(str(obj),
                         "[Place] ({}) {}".format(obj.id, obj.__dict__))


class TestPlaceMethods(PlaceTestCase):
    """Tests save and to_dict on Place."""

    def test_save_updates_updated_at(self):
        """save moves updated_at forward."""
        obj = Place()
        before = obj.updated_at
        time.sleep(0.01)
        obj.save()
        self.assertGreater(obj.updated_at, before)

    def test_save_writes_file(self):
        """save writes the instance to file.json."""
        obj = Place()
        obj.save()
        with open("file.json") as file:
            self.assertIn("Place." + obj.id, json.load(file))

    def test_to_dict(self):
        """to_dict adds __class__ and converts the datetimes."""
        obj = Place()
        data = obj.to_dict()
        self.assertEqual(data["__class__"], "Place")
        self.assertEqual(data["created_at"], obj.created_at.isoformat())
        self.assertEqual(data["updated_at"], obj.updated_at.isoformat())

    def test_to_dict_set_attribute(self):
        """An attribute set on the instance appears in to_dict."""
        obj = Place()
        obj.city_id = "Betty"
        self.assertEqual(obj.to_dict()["city_id"], "Betty")


if __name__ == "__main__":
    unittest.main()
