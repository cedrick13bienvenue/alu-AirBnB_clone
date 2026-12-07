#!/usr/bin/python3
"""Entry point of the command interpreter for the AirBnB clone."""
import cmd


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


if __name__ == '__main__':
    HBNBCommand().cmdloop()
