#!/usr/bin/python3
"""Entry point of the command interpreter for the AirBnB clone."""
import cmd
import shlex

from models import storage
from models.engine.file_storage import FileStorage


def parse(arg):
    """Split a command line into arguments, keeping quoted strings."""
    try:
        return shlex.split(arg)
    except ValueError:
        return arg.split()


class HBNBCommand(cmd.Cmd):
    """Command interpreter that manages the AirBnB objects."""

    prompt = "(hbnb) "

    def emptyline(self):
        """Do nothing when an empty line is entered."""

    def do_quit(self, arg):
        """Quit command to exit the program
        """
        return True

    def do_EOF(self, arg):
        """EOF command to exit the program
        """
        print()
        return True

    def get_class(self, args):
        """Return the class named in args, or print the matching error."""
        if not args:
            print("** class name missing **")
            return None
        cls = FileStorage.classes.get(args[0])
        if cls is None:
            print("** class doesn't exist **")
        return cls

    def get_instance(self, args):
        """Return the instance named by class and id, or print an error."""
        if self.get_class(args) is None:
            return None
        if len(args) < 2:
            print("** instance id missing **")
            return None
        obj = storage.all().get("{}.{}".format(args[0], args[1]))
        if obj is None:
            print("** no instance found **")
        return obj

    def do_create(self, arg):
        """Create a new instance of a class, save it and print its id
        Usage: create <class name>
        """
        cls = self.get_class(parse(arg))
        if cls is None:
            return
        obj = cls()
        obj.save()
        print(obj.id)

    def do_show(self, arg):
        """Print the string representation of an instance
        Usage: show <class name> <id>
        """
        obj = self.get_instance(parse(arg))
        if obj is not None:
            print(obj)

    def do_destroy(self, arg):
        """Delete an instance and save the change to the JSON file
        Usage: destroy <class name> <id>
        """
        args = parse(arg)
        obj = self.get_instance(args)
        if obj is None:
            return
        del storage.all()["{}.{}".format(args[0], args[1])]
        storage.save()


if __name__ == '__main__':
    HBNBCommand().cmdloop()
