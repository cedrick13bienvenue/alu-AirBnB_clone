#!/usr/bin/python3
"""Defines the BaseModel class that every AirBnB model inherits from."""
import uuid
from datetime import datetime

import models


class BaseModel:
    """Holds the id, the timestamps and the serialization of a model."""

    def __init__(self, *args, **kwargs):
        """Create a new instance, or rebuild one from a dictionary.

        Args:
            *args: Unused positional arguments.
            **kwargs: Attribute names and values, as produced by to_dict.
        """
        if kwargs:
            for key, value in kwargs.items():
                if key == "__class__":
                    continue
                if key in ("created_at", "updated_at") and \
                        isinstance(value, str):
                    value = datetime.fromisoformat(value)
                setattr(self, key, value)
        else:
            self.id = str(uuid.uuid4())
            self.created_at = datetime.now()
            self.updated_at = self.created_at
            models.storage.new(self)

    def __str__(self):
        """Return the string form [<class name>] (<id>) <__dict__>."""
        return "[{}] ({}) {}".format(type(self).__name__, self.id,
                                     self.__dict__)

    def save(self):
        """Refresh updated_at and write every object to the JSON file."""
        self.updated_at = datetime.now()
        models.storage.save()

    def to_dict(self):
        """Return a dictionary of the instance with ISO format datetimes."""
        dictionary = dict(self.__dict__)
        dictionary["__class__"] = type(self).__name__
        for key in ("created_at", "updated_at"):
            if isinstance(dictionary.get(key), datetime):
                dictionary[key] = dictionary[key].isoformat()
        return dictionary
