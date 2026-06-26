# Password Generator

A portable and secure comand-line password generator written in Python.

This project allows users to generate strong passwords using multiple generation methods while relying exclusively on Python's standard library. It was designed for educational purposes, portability, and cybersecurity practice.

---

## Features

### Random Password Generatioon

- Generate cryptographically secure passwords using Python's `secrets` module.
- Exclude ambiguous characters such as:

```text
0 O o I l 1 |
```

- Generate multiple passwords in a single execution.
- Display  the estimated entropy of generated passwords.

### Password Pattern Generation

Generate passwords according to a custom model.

Choose which character categories to include:
  - Letters
  - Digits
  - Symbols

Exapmple:

```text
Model: LLLSDDSL
Generated password: AbC@73!x
```

Supported pattern symbols:

| Symbol | Description |
|:------:|:-----------:|
| L | Letter |
| D | Digit |
| S | Symbol |

### Secret Sentence Mode

Create memorable passwords from user-defined sentences.

Example:

```text
Input:
My favorite game

Output:
MY.f4v0r173.g4M3
```

Short sentences are automatically extended to improve security.

### Passphrase Generation

Generate secure passphrases using a wordlist.

Example:

```text
River-Tiger-Moon-Forest
```

#### Features

- Unique words only.
- Custom number of words.
- Entropy estimation.

### Session History

- Keep track of all generated passwords during the current session.
- Display generation history.
- Clear history at any time

### Backup System

- Save the session history into timestamped backup files.
- Automatic creation of the backup directory

```text
Backup_2026-06-25_15-12-08.txt
```

---

## How It Works

The program uses Python's `secrets` module to generate cryptographically secure random values.

Unlike the `random` module, `secrets` relies on the operating system's secure random number generator, making generated password suitable for real-world security applications.

The application offers several generation modes:

1. Completely random passwords.

2. Pattern-based passwords.

3. Secret sentence transformation.

4. Passphrase generation.

Every generated password is automatically stored in the current session history.

---

## Project Structure

```text
password-generator/
|
|--- main.py
|--- constants.py
|--- README.md
|--- LICENSE
|
|--- src/
|    |--- generators/
|    |    |--- __init.py
|    |    |--- model_generator.py
|    |    |--- passphrase.py
|    |    |--- random_generator.py
|    |    |--- secret_sentence.py
|    |
|    |--- menus/
|    |    |--- __init__.py
|    |    |--- passphrase_menu.py
|    |    |--- random_menu.py
|    |    |--- secret_menu.py
|    |
|    |--- utils/
|    |    |--- __init__.py
|    |    |--- entropy.py
|    |    |--- history.py
|    |    |--- Utils.py
|    |
|    |--- constants.py
|
|--- data/
|    |--- passphrase_wordlist.txt
|
|--- Backup/
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/Maheva-Christan/password-generator.git
```

Move into the directory

```bash
cd password-generator
```

Run the program:

```bash
python main.py
```

No additional packages are required.

---

## Usage

Launch the program

```bash
python main.py
```

No additional installation is required.

Main menu example

```text
1) Random password
2) A secret sentence
3) Passphrase
4) History
5) Clear the history
6) Clear the terminal
7) Exit
```

Follow the on-screen instructions to generate passwords.

---

## Responsible Use

This project is intended exclusively for legal, ethical, and educational purposes.

Users are solely responsible for how generated passwords are used.

The author is not responsible for:

- Loss of accounts.

- Misuse of generated passwords.

- Unauthorized access to systems.

- Any damage caused by improper use of this software.

Always comply with local laws and ethical guidelines.

---

## Limitations

Current limitations include:

- Password backups are stored in plain text and are not encrypted.

- No integrated password manager.

- No clipboard integration.

- No graphical user interface.

- Session history is lost if not manually saved.

- Passphrase quality depends on the provided wordlist.

---

## Educational Purpose

This project was primarily developed as a learning exercise in Python and cybersecurity.

Concepts explored include:

- Secure randomness.

- Password generation techniqes.

- Entropy estimation.

- File handling.

- Exception handling.

- Input validation.

- Modular software design.

- Session management.

- Cross-platform compatibility.

- Command-line application development.

---

## Future Imporvements

Planed or future improvements:

- Memorable password generation.

- Export to encrypted storage.

- Password strength auditing against common passwords.

- Integrate this project into a larger cybersecurity toolkit.

---

## License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute this project in accordance with the license terms.

See the `LICENSE` file for more information.
