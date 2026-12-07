#!/usr/bin/python3
"""Defines the FileStorage class that saves objects to a JSON file."""
import json

from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class FileStorage:
    """Serializes instances to a JSON file and deserializes them back."""

    __file_path = "file.json"
    __objects = {}
    classes = {
        "BaseModel": BaseModel,
        "User": User,
        "State": State,
        "City": City,
        "Amenity": Amenity,
        "Place": Place,
        "Review": Review,
    }

    def all(self):
        """Return the dictionary of every stored object."""
        return FileStorage.__objects

    def new(self, obj):
        """Store obj under the key <class name>.<id>."""
        key = "{}.{}".format(type(obj).__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Serialize every stored object to the JSON file."""
        data = {key: obj.to_dict()
                for key, obj in FileStorage.__objects.items()}
        with open(FileStorage.__file_path, "w", encoding="utf-8") as file:
            json.dump(data, file)

    def reload(self):
        """Load the objects from the JSON file, if the file exists."""
        try:
            with open(FileStorage.__file_path, encoding="utf-8") as file:
                data = json.load(file)
        except (FileNotFoundError, ValueError):
            return
        for key, value in data.items():
            cls = FileStorage.classes.get(value.get("__class__"))
            if cls is not None:
                FileStorage.__objects[key] = cls(**value)
