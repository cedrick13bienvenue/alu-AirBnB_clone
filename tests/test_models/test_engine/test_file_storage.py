#!/usr/bin/python3
"""Unit tests for the FileStorage class."""
import json
import os
import unittest

import models
from models.amenity import Amenity
from models.base_model import BaseModel
from models.city import City
from models.engine.file_storage import FileStorage
from models.place import Place
from models.review import Review
from models.state import State
from models.user import User

CLASSES = [BaseModel, User, State, City, Amenity, Place, Review]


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


class FileStorageTestCase(unittest.TestCase):
    """Resets the storage before and after each test."""

    def setUp(self):
        """Empty the stored objects and remove file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Empty the stored objects and remove file.json."""
        self.setUp()


class TestFileStorageDocs(unittest.TestCase):
    """Checks the documentation of the file_storage module."""

    def test_module_doc(self):
        """The module has a docstring."""
        self.assertTrue(len(models.engine.file_storage.__doc__) > 10)

    def test_class_doc(self):
        """The class has a docstring."""
        self.assertTrue(len(FileStorage.__doc__) > 10)

    def test_methods_doc(self):
        """Every public method has a docstring."""
        for name in ("all", "new", "save", "reload"):
            self.assertTrue(len(getattr(FileStorage, name).__doc__) > 10)


class TestFileStorageAttributes(FileStorageTestCase):
    """Tests the class attributes and the storage instance."""

    def test_file_path(self):
        """__file_path is the string file.json."""
        self.assertEqual(FileStorage._FileStorage__file_path, "file.json")

    def test_objects_is_dict(self):
        """__objects is a dictionary."""
        self.assertIsInstance(FileStorage._FileStorage__objects, dict)

    def test_storage_instance(self):
        """models.storage is a FileStorage instance."""
        self.assertIsInstance(models.storage, FileStorage)

    def test_no_args(self):
        """FileStorage takes no argument."""
        with self.assertRaises(TypeError):
            FileStorage(None)


class TestFileStorageAll(FileStorageTestCase):
    """Tests the all method."""

    def test_returns_dict(self):
        """all returns a dictionary."""
        self.assertIsInstance(models.storage.all(), dict)

    def test_returns_objects(self):
        """all returns the __objects dictionary itself."""
        self.assertIs(models.storage.all(),
                      FileStorage._FileStorage__objects)

    def test_empty(self):
        """all is empty when nothing was created."""
        self.assertEqual(models.storage.all(), {})

    def test_with_arg(self):
        """all takes no argument."""
        with self.assertRaises(TypeError):
            models.storage.all(None)


class TestFileStorageNew(FileStorageTestCase):
    """Tests the new method."""

    def test_new_every_class(self):
        """Every model is stored under <class name>.<id>."""
        for cls in CLASSES:
            obj = cls()
            key = "{}.{}".format(cls.__name__, obj.id)
            self.assertIs(models.storage.all()[key], obj)

    def test_new_explicit(self):
        """new stores an object built from a dictionary."""
        stamp = "2017-09-28T21:03:54.052298"
        obj = User(id="abc", created_at=stamp, updated_at=stamp)
        models.storage.new(obj)
        self.assertIs(models.storage.all()["User.abc"], obj)

    def test_new_none(self):
        """new raises an error for None."""
        with self.assertRaises(AttributeError):
            models.storage.new(None)

    def test_new_two_args(self):
        """new takes a single object."""
        with self.assertRaises(TypeError):
            models.storage.new(BaseModel(), 1)


class TestFileStorageSave(FileStorageTestCase):
    """Tests the save method."""

    def test_save_creates_file(self):
        """save creates file.json."""
        BaseModel()
        models.storage.save()
        self.assertTrue(os.path.exists("file.json"))

    def test_save_content(self):
        """file.json holds the to_dict of every object."""
        objects = [cls() for cls in CLASSES]
        models.storage.save()
        with open("file.json") as file:
            data = json.load(file)
        for obj in objects:
            key = "{}.{}".format(type(obj).__name__, obj.id)
            self.assertEqual(data[key], obj.to_dict())

    def test_save_empty(self):
        """save writes an empty JSON object when nothing is stored."""
        models.storage.save()
        with open("file.json") as file:
            self.assertEqual(json.load(file), {})

    def test_save_with_arg(self):
        """save takes no argument."""
        with self.assertRaises(TypeError):
            models.storage.save(None)


class TestFileStorageReload(FileStorageTestCase):
    """Tests the reload method."""

    def test_reload_every_class(self):
        """reload rebuilds every saved object with its class."""
        objects = [cls() for cls in CLASSES]
        models.storage.save()
        FileStorage._FileStorage__objects = {}
        models.storage.reload()
        stored = models.storage.all()
        for obj in objects:
            key = "{}.{}".format(type(obj).__name__, obj.id)
            self.assertIn(key, stored)
            self.assertIs(type(stored[key]), type(obj))
            self.assertEqual(stored[key].to_dict(), obj.to_dict())

    def test_reload_attributes(self):
        """reload keeps attributes added to an instance."""
        user = User()
        user.first_name = "Betty"
        user.save()
        FileStorage._FileStorage__objects = {}
        models.storage.reload()
        self.assertEqual(models.storage.all()["User." + user.id].first_name,
                         "Betty")

    def test_reload_no_file(self):
        """reload does nothing when file.json does not exist."""
        models.storage.reload()
        self.assertEqual(models.storage.all(), {})

    def test_reload_with_arg(self):
        """reload takes no argument."""
        with self.assertRaises(TypeError):
            models.storage.reload(None)


if __name__ == "__main__":
    unittest.main()
