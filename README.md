# AirBnB clone - The console

## Description
This project is the first step of a full AirBnB clone web application. It
builds the data layer and a command interpreter to manage the objects of the
application:

- `BaseModel` takes care of the initialization, serialization, and
  deserialization of every model.
- The serialization flow is: instance <-> dictionary <-> JSON string <-> file.
- `User`, `State`, `City`, `Amenity`, `Place`, and `Review` inherit from
  `BaseModel`.
- `FileStorage` is the first storage engine: it saves every object to
  `file.json` and reloads them when the application starts.
- Every class and the storage engine are covered by unit tests.

## The command interpreter
The console works like a small shell limited to managing AirBnB objects: it
can create an object, retrieve it from the file, update its attributes, list
objects, and destroy them.

### How to start it
Interactive mode:
```
$ ./console.py
(hbnb)
```

Non-interactive mode:
```
$ echo "help" | ./console.py
```

### How to use it
| Command | Usage | Description |
| --- | --- | --- |
| `create` | `create <class name>` | Creates an instance, saves it, and prints its id |
| `show` | `show <class name> <id>` | Prints the string representation of an instance |
| `destroy` | `destroy <class name> <id>` | Deletes an instance and saves the change |
| `all` | `all [<class name>]` | Prints every instance, or every instance of one class |
| `update` | `update <class name> <id> <attribute name> "<attribute value>"` | Adds or updates one attribute and saves the change |
| `help` | `help [<command>]` | Lists the commands or shows the help of one command |
| `quit` / `EOF` | `quit` or Ctrl-D | Exits the program |

Available classes: `BaseModel`, `User`, `State`, `City`, `Amenity`, `Place`,
`Review`.

Errors are reported in argument order: `** class name missing **`,
`** class doesn't exist **`, `** instance id missing **`,
`** no instance found **`, `** attribute name missing **`, and
`** value missing **`.

### Examples
```
$ ./console.py
(hbnb) help

Documented commands (type help <topic>):
========================================
EOF  all  create  destroy  help  quit  show  update

(hbnb) create User
246c227a-d5c1-403d-9bc7-6a47bb9f0f68
(hbnb) update User 246c227a-d5c1-403d-9bc7-6a47bb9f0f68 first_name "Betty"
(hbnb) show User 246c227a-d5c1-403d-9bc7-6a47bb9f0f68
[User] (246c227a-d5c1-403d-9bc7-6a47bb9f0f68) {'id': '246c227a-d5c1-403d-9bc7-6a47bb9f0f68', 'created_at': datetime.datetime(2017, 9, 28, 21, 12, 19, 611352), 'updated_at': datetime.datetime(2017, 9, 28, 21, 12, 19, 611363), 'first_name': 'Betty'}
(hbnb) all MyModel
** class doesn't exist **
(hbnb) destroy User 246c227a-d5c1-403d-9bc7-6a47bb9f0f68
(hbnb) show User 246c227a-d5c1-403d-9bc7-6a47bb9f0f68
** no instance found **
(hbnb) quit
$
```

## Project structure
| Path | Description |
| --- | --- |
| `console.py` | Entry point of the command interpreter |
| `models/base_model.py` | `BaseModel`, the parent class of every model |
| `models/engine/file_storage.py` | `FileStorage`, the JSON file storage engine |
| `models/__init__.py` | Creates the unique `storage` instance and reloads it |
| `models/user.py` | `User` |
| `models/state.py` | `State` |
| `models/city.py` | `City` |
| `models/amenity.py` | `Amenity` |
| `models/place.py` | `Place` |
| `models/review.py` | `Review` |
| `tests/` | Unit tests, with the same layout as the project |

## Tests
```
python3 -m unittest discover tests
echo "python3 -m unittest discover tests" | bash
```

## Requirements
- Ubuntu 20.04 LTS, Python 3.8.5
- Code follows `pycodestyle` 2.7

## Web static
The `web_static` folder holds the static HTML and CSS prototype of the
front end. See [web_static/README.md](./web_static/README.md).
