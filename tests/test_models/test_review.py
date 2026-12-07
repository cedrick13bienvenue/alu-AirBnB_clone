#!/usr/bin/python3
"""Unit tests for the Review class."""
import json
import os
import time
import unittest
from datetime import datetime

import models
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.review import Review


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


class ReviewTestCase(unittest.TestCase):
    """Resets the storage before and after each test."""

    def setUp(self):
        """Empty the stored objects and remove file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Empty the stored objects and remove file.json."""
        self.setUp()


class TestReviewDocs(unittest.TestCase):
    """Checks the documentation of the review module."""

    def test_module_doc(self):
        """The module has a docstring."""
        self.assertTrue(len(models.review.__doc__) > 5)

    def test_class_doc(self):
        """The class has a docstring."""
        self.assertTrue(len(Review.__doc__) > 10)


class TestReviewAttributes(ReviewTestCase):
    """Tests the class attributes of Review."""

    def test_is_subclass(self):
        """Review inherits from BaseModel."""
        self.assertTrue(issubclass(Review, BaseModel))
        self.assertIsInstance(Review(), BaseModel)

    def test_place_id(self):
        """place_id is a str class attribute set to an empty string."""
        self.assertIn("place_id", Review.__dict__)
        self.assertIsInstance(Review.place_id, str)
        self.assertEqual(Review.place_id, "")
        self.assertNotIn("place_id", Review().__dict__)

    def test_user_id(self):
        """user_id is a str class attribute set to an empty string."""
        self.assertIn("user_id", Review.__dict__)
        self.assertIsInstance(Review.user_id, str)
        self.assertEqual(Review.user_id, "")
        self.assertNotIn("user_id", Review().__dict__)

    def test_text(self):
        """text is a str class attribute set to an empty string."""
        self.assertIn("text", Review.__dict__)
        self.assertIsInstance(Review.text, str)
        self.assertEqual(Review.text, "")
        self.assertNotIn("text", Review().__dict__)


class TestReviewInit(ReviewTestCase):
    """Tests the creation of Review instances."""

    def test_id_is_str(self):
        """The id is a string."""
        self.assertIsInstance(Review().id, str)

    def test_ids_are_unique(self):
        """Two instances get different ids."""
        self.assertNotEqual(Review().id, Review().id)

    def test_timestamps_are_datetimes(self):
        """created_at and updated_at are datetimes."""
        obj = Review()
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_new_instance_is_stored(self):
        """A new instance is added to storage."""
        obj = Review()
        self.assertIs(models.storage.all()["Review." + obj.id], obj)

    def test_from_dict(self):
        """An instance rebuilt from to_dict keeps the same values."""
        obj = Review()
        new = Review(**obj.to_dict())
        self.assertEqual(new.__dict__, obj.__dict__)
        self.assertIsNot(new, obj)

    def test_str_format(self):
        """__str__ prints [Review] (<id>) <__dict__>."""
        obj = Review()
        self.assertEqual(str(obj),
                         "[Review] ({}) {}".format(obj.id, obj.__dict__))


class TestReviewMethods(ReviewTestCase):
    """Tests save and to_dict on Review."""

    def test_save_updates_updated_at(self):
        """save moves updated_at forward."""
        obj = Review()
        before = obj.updated_at
        time.sleep(0.01)
        obj.save()
        self.assertGreater(obj.updated_at, before)

    def test_save_writes_file(self):
        """save writes the instance to file.json."""
        obj = Review()
        obj.save()
        with open("file.json") as file:
            self.assertIn("Review." + obj.id, json.load(file))

    def test_to_dict(self):
        """to_dict adds __class__ and converts the datetimes."""
        obj = Review()
        data = obj.to_dict()
        self.assertEqual(data["__class__"], "Review")
        self.assertEqual(data["created_at"], obj.created_at.isoformat())
        self.assertEqual(data["updated_at"], obj.updated_at.isoformat())

    def test_to_dict_set_attribute(self):
        """An attribute set on the instance appears in to_dict."""
        obj = Review()
        obj.place_id = "Betty"
        self.assertEqual(obj.to_dict()["place_id"], "Betty")


if __name__ == "__main__":
    unittest.main()
