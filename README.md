# Email Validator

A simple command-line email validator written in Python. It accepts an email
address, performs a basic format check, and keeps valid addresses in memory
until the program exits.

## Features

- Validates email addresses using an `@` and `.` check
- Displays saved valid email addresses
- Includes a color-coded terminal menu
- Runs as an interactive command-line application

## Requirements

- Python 3
- [colorama](https://pypi.org/project/colorama/)

## Installation

Clone or download this project, then install the Python dependency:

```bash
pip install colorama
```

## Usage

Run the application from the project directory:

```bash
python validator.py
```

Choose one of the menu options:

1. **Execute** - Enter and validate an email address.
2. **View mails** - Display all valid email addresses saved during the current session.
3. **Exit** - Close the application.
ARCHITECTURE
[![Architecture diagram of benson-oss/validator](https://gitdiagram.com/benson-oss/validator/diagram.png)](https://gitdiagram.com/benson-oss/validator?utm_source=readme&utm_medium=picture)

## Validation Behavior

An address is considered valid when it contains both `@` and `.`, and the final
dot appears after `@`. Saved addresses are kept only in memory and are cleared
when the program is closed.

This validator performs basic syntax checks and does not verify that an address
exists or can receive email.
