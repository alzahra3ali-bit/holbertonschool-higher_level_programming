#!/usr/bin/env python3
"""Module for serializing and deserializing a custom class using pickle."""
import pickle


class CustomObject:
    """Custom object with serialization and deserialization support."""

    def __init__(self, name, age, is_student):
        """Initialize a CustomObject instance."""
        self.name = name
        self.age = age
        self.is_student = is_student

    def display(self):
        """Print the object's attributes in the required format."""
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Is Student: {self.is_student}")

    def serialize(self, filename):
        """Serialize the current instance to a file using pickle."""
        try:
            with open(filename, "wb") as file:
                pickle.dump(self, file)
        except Exception:
            return None

    @classmethod
    def deserialize(cls, filename):
        """Deserialize and return a CustomObject instance from a file."""
        try:
            with open(filename, "rb") as file:
                obj = pickle.load(file)
                return obj if isinstance(obj, cls) else None
        except Exception:
            return None
