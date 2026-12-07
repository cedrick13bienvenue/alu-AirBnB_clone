#!/usr/bin/python3
"""Unit tests for the User class."""
import json
import os
import time
import unittest
from datetime import datetime

import models
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.user import User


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


class UserTestCase(unittest.TestCase):
    """Resets the storage before and after each test."""

    def setUp(self):
        """Empty the stored objects and remove file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Empty the stored objects and remove file.json."""
        self.setUp()


class TestUserDocs(unittest.TestCase):
    """Checks the documentation of the user module."""

    def test_module_doc(self):
        """The module has a docstring."""
        self.assertTrue(len(models.user.__doc__) > 5)

    def test_class_doc(self):
        """The class has a docstring."""
        self.assertTrue(len(User.__doc__) > 10)


class TestUserAttributes(UserTestCase):
    """Tests the class attributes of User."""

    def test_is_subclass(self):
        """User inherits from BaseModel."""
        self.assertTrue(issubclass(User, BaseModel))
        self.assertIsInstance(User(), BaseModel)

    def test_email(self):
        """email is a str class attribute set to an empty string."""
        self.assertIn("email", User.__dict__)
        self.assertIsInstance(User.email, str)
        self.assertEqual(User.email, "")
        self.assertNotIn("email", User().__dict__)

    def test_password(self):
        """password is a str class attribute set to an empty string."""
        self.assertIn("password", User.__dict__)
        self.assertIsInstance(User.password, str)
        self.assertEqual(User.password, "")
        self.assertNotIn("password", User().__dict__)

    def test_first_name(self):
        """first_name is a str class attribute set to an empty string."""
        self.assertIn("first_name", User.__dict__)
        self.assertIsInstance(User.first_name, str)
        self.assertEqual(User.first_name, "")
        self.assertNotIn("first_name", User().__dict__)

    def test_last_name(self):
        """last_name is a str class attribute set to an empty string."""
        self.assertIn("last_name", User.__dict__)
        self.assertIsInstance(User.last_name, str)
        self.assertEqual(User.last_name, "")
        self.assertNotIn("last_name", User().__dict__)


class TestUserInit(UserTestCase):
    """Tests the creation of User instances."""

    def test_id_is_str(self):
        """The id is a string."""
        self.assertIsInstance(User().id, str)

    def test_ids_are_unique(self):
        """Two instances get different ids."""
        self.assertNotEqual(User().id, User().id)

    def test_timestamps_are_datetimes(self):
        """created_at and updated_at are datetimes."""
        obj = User()
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_new_instance_is_stored(self):
        """A new instance is added to storage."""
        obj = User()
        self.assertIs(models.storage.all()["User." + obj.id], obj)

    def test_from_dict(self):
        """An instance rebuilt from to_dict keeps the same values."""
        obj = User()
        new = User(**obj.to_dict())
        self.assertEqual(new.__dict__, obj.__dict__)
        self.assertIsNot(new, obj)

    def test_str_format(self):
        """__str__ prints [User] (<id>) <__dict__>."""
        obj = User()
        self.assertEqual(str(obj),
                         "[User] ({}) {}".format(obj.id, obj.__dict__))


class TestUserMethods(UserTestCase):
    """Tests save and to_dict on User."""

    def test_save_updates_updated_at(self):
        """save moves updated_at forward."""
        obj = User()
        before = obj.updated_at
        time.sleep(0.01)
        obj.save()
        self.assertGreater(obj.updated_at, before)

    def test_save_writes_file(self):
        """save writes the instance to file.json."""
        obj = User()
        obj.save()
        with open("file.json") as file:
            self.assertIn("User." + obj.id, json.load(file))

    def test_to_dict(self):
        """to_dict adds __class__ and converts the datetimes."""
        obj = User()
        data = obj.to_dict()
        self.assertEqual(data["__class__"], "User")
        self.assertEqual(data["created_at"], obj.created_at.isoformat())
        self.assertEqual(data["updated_at"], obj.updated_at.isoformat())

    def test_to_dict_set_attribute(self):
        """An attribute set on the instance appears in to_dict."""
        obj = User()
        obj.email = "Betty"
        self.assertEqual(obj.to_dict()["email"], "Betty")


if __name__ == "__main__":
    unittest.main()
