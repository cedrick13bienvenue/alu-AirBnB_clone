#!/usr/bin/python3
"""Unit tests for the BaseModel class."""
import json
import os
import time
import unittest
from datetime import datetime

import models
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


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


class BaseModelTestCase(unittest.TestCase):
    """Resets the storage before and after each test."""

    def setUp(self):
        """Empty the stored objects and remove file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Empty the stored objects and remove file.json."""
        self.setUp()


class TestBaseModelDocs(unittest.TestCase):
    """Checks the documentation of the base_model module."""

    def test_module_doc(self):
        """The module has a docstring."""
        self.assertTrue(len(models.base_model.__doc__) > 10)

    def test_class_doc(self):
        """The class has a docstring."""
        self.assertTrue(len(BaseModel.__doc__) > 10)

    def test_methods_doc(self):
        """Every public method has a docstring."""
        for name in ("__init__", "__str__", "save", "to_dict"):
            self.assertTrue(len(getattr(BaseModel, name).__doc__) > 10)


class TestBaseModelInit(BaseModelTestCase):
    """Tests the creation of new BaseModel instances."""

    def test_instance_type(self):
        """A new object is a BaseModel."""
        self.assertIsInstance(BaseModel(), BaseModel)

    def test_id_is_str(self):
        """The id is a string."""
        self.assertIsInstance(BaseModel().id, str)

    def test_ids_are_unique(self):
        """Two instances get different ids."""
        self.assertNotEqual(BaseModel().id, BaseModel().id)

    def test_created_at_is_datetime(self):
        """created_at is a datetime."""
        self.assertIsInstance(BaseModel().created_at, datetime)

    def test_updated_at_is_datetime(self):
        """updated_at is a datetime."""
        self.assertIsInstance(BaseModel().updated_at, datetime)

    def test_timestamps_equal_on_creation(self):
        """created_at and updated_at match on a new instance."""
        model = BaseModel()
        self.assertEqual(model.created_at, model.updated_at)

    def test_created_at_order(self):
        """An instance created later has a later created_at."""
        first = BaseModel()
        time.sleep(0.01)
        second = BaseModel()
        self.assertLess(first.created_at, second.created_at)

    def test_new_instance_is_stored(self):
        """A new instance is added to storage."""
        model = BaseModel()
        self.assertIn("BaseModel." + model.id, models.storage.all())
        self.assertIs(models.storage.all()["BaseModel." + model.id], model)

    def test_args_unused(self):
        """Positional arguments are ignored."""
        model = BaseModel(None, 12)
        self.assertNotIn(None, model.__dict__.values())
        self.assertIsInstance(model.id, str)

    def test_custom_attributes(self):
        """Attributes can be added to an instance."""
        model = BaseModel()
        model.name = "My First Model"
        model.my_number = 89
        self.assertEqual(model.name, "My First Model")
        self.assertEqual(model.my_number, 89)


class TestBaseModelKwargs(BaseModelTestCase):
    """Tests the creation of instances from a dictionary."""

    def test_from_to_dict(self):
        """An instance rebuilt from to_dict keeps the same values."""
        model = BaseModel()
        model.name = "My_First_Model"
        model.my_number = 89
        new = BaseModel(**model.to_dict())
        self.assertEqual(new.id, model.id)
        self.assertEqual(new.created_at, model.created_at)
        self.assertEqual(new.updated_at, model.updated_at)
        self.assertEqual(new.name, "My_First_Model")
        self.assertEqual(new.my_number, 89)
        self.assertIsNot(new, model)

    def test_datetimes_are_converted(self):
        """created_at and updated_at strings become datetimes."""
        new = BaseModel(**BaseModel().to_dict())
        self.assertIsInstance(new.created_at, datetime)
        self.assertIsInstance(new.updated_at, datetime)

    def test_class_key_not_added(self):
        """The __class__ key is not set as an attribute."""
        new = BaseModel(**BaseModel().to_dict())
        self.assertNotIn("__class__", new.__dict__)

    def test_same_dict(self):
        """The rebuilt instance has the same __dict__."""
        model = BaseModel()
        self.assertEqual(BaseModel(**model.to_dict()).__dict__,
                         model.__dict__)

    def test_kwargs_values(self):
        """Every key of kwargs becomes an attribute."""
        stamp = "2017-09-28T21:03:54.052298"
        new = BaseModel(id="345", created_at=stamp, updated_at=stamp)
        self.assertEqual(new.id, "345")
        self.assertEqual(new.created_at, datetime(2017, 9, 28, 21, 3, 54,
                                                  52298))

    def test_kwargs_not_stored(self):
        """An instance built from kwargs is not added to storage."""
        stamp = "2017-09-28T21:03:54.052298"
        BaseModel(id="345", created_at=stamp, updated_at=stamp)
        self.assertNotIn("BaseModel.345", models.storage.all())

    def test_args_and_kwargs(self):
        """kwargs are used and args are ignored."""
        stamp = "2017-09-28T21:03:54.052298"
        new = BaseModel("12", id="345", created_at=stamp, updated_at=stamp)
        self.assertEqual(new.id, "345")


class TestBaseModelStr(BaseModelTestCase):
    """Tests the string representation."""

    def test_str_format(self):
        """__str__ prints [<class name>] (<id>) <__dict__>."""
        model = BaseModel()
        expected = "[BaseModel] ({}) {}".format(model.id, model.__dict__)
        self.assertEqual(str(model), expected)

    def test_str_with_attributes(self):
        """Added attributes appear in the string."""
        model = BaseModel()
        model.name = "Betty"
        self.assertIn("'name': 'Betty'", str(model))


class TestBaseModelSave(BaseModelTestCase):
    """Tests the save method."""

    def test_save_updates_updated_at(self):
        """save moves updated_at forward."""
        model = BaseModel()
        before = model.updated_at
        time.sleep(0.01)
        model.save()
        self.assertGreater(model.updated_at, before)

    def test_save_keeps_created_at(self):
        """save does not change created_at."""
        model = BaseModel()
        before = model.created_at
        model.save()
        self.assertEqual(model.created_at, before)

    def test_save_writes_file(self):
        """save writes the instance to file.json."""
        model = BaseModel()
        model.save()
        with open("file.json") as file:
            data = json.load(file)
        self.assertIn("BaseModel." + model.id, data)
        self.assertEqual(data["BaseModel." + model.id]["id"], model.id)

    def test_save_with_arg(self):
        """save takes no argument."""
        with self.assertRaises(TypeError):
            BaseModel().save(None)


class TestBaseModelToDict(BaseModelTestCase):
    """Tests the to_dict method."""

    def test_returns_dict(self):
        """to_dict returns a dictionary."""
        self.assertIsInstance(BaseModel().to_dict(), dict)

    def test_keys(self):
        """to_dict has the instance keys and __class__."""
        model = BaseModel()
        model.name = "Holberton"
        keys = set(model.to_dict())
        self.assertEqual(keys, {"id", "created_at", "updated_at", "name",
                                "__class__"})

    def test_class_name(self):
        """__class__ holds the class name."""
        self.assertEqual(BaseModel().to_dict()["__class__"], "BaseModel")

    def test_datetime_strings(self):
        """created_at and updated_at are ISO format strings."""
        model = BaseModel()
        data = model.to_dict()
        self.assertIsInstance(data["created_at"], str)
        self.assertEqual(data["created_at"], model.created_at.isoformat())
        self.assertEqual(data["updated_at"], model.updated_at.isoformat())

    def test_format(self):
        """The datetime strings follow %Y-%m-%dT%H:%M:%S.%f."""
        model = BaseModel()
        model.created_at = datetime(2017, 6, 14, 22, 31, 3, 285259)
        self.assertEqual(model.to_dict()["created_at"],
                         "2017-06-14T22:31:03.285259")

    def test_does_not_change_instance(self):
        """to_dict leaves the instance attributes untouched."""
        model = BaseModel()
        model.to_dict()
        self.assertIsInstance(model.created_at, datetime)
        self.assertNotIn("__class__", model.__dict__)

    def test_to_dict_with_arg(self):
        """to_dict takes no argument."""
        with self.assertRaises(TypeError):
            BaseModel().to_dict(None)


if __name__ == "__main__":
    unittest.main()
