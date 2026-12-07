#!/usr/bin/python3
"""Defines the BaseModel class that every AirBnB model inherits from."""
import uuid
from datetime import datetime


class BaseModel:
    """Holds the id, the timestamps and the serialization of a model."""

    def __init__(self):
        """Create a new instance with a unique id and timestamps."""
        self.id = str(uuid.uuid4())
        self.created_at = datetime.now()
        self.updated_at = self.created_at

    def __str__(self):
        """Return the string form [<class name>] (<id>) <__dict__>."""
        return "[{}] ({}) {}".format(type(self).__name__, self.id,
                                     self.__dict__)

    def save(self):
        """Refresh updated_at with the current datetime."""
        self.updated_at = datetime.now()

    def to_dict(self):
        """Return a dictionary of the instance with ISO format datetimes."""
        dictionary = dict(self.__dict__)
        dictionary["__class__"] = type(self).__name__
        for key in ("created_at", "updated_at"):
            if isinstance(dictionary.get(key), datetime):
                dictionary[key] = dictionary[key].isoformat()
        return dictionary
