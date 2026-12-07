#!/usr/bin/python3
"""Defines the Amenity class."""
from models.base_model import BaseModel


class Amenity(BaseModel):
    """An amenity a place can offer, such as Wifi."""

    name = ""
