#!/usr/bin/python3
"""Defines the User class."""
from models.base_model import BaseModel


class User(BaseModel):
    """A user of the AirBnB clone, with an email, password and names."""

    email = ""
    password = ""
    first_name = ""
    last_name = ""
