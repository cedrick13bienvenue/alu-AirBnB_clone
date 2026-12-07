#!/usr/bin/python3
"""Defines the City class."""
from models.base_model import BaseModel


class City(BaseModel):
    """A city that belongs to a state."""

    state_id = ""
    name = ""
