# Password Generator

A simple and secure comand-line password generator written in Python.

This project allows users to generate strong random passwords or create memorable passwords from secret sentences. It was designed with simplicity, portability, and security in mind, using only Python's standard library.

---

## Features

- Generate cryptographically secure random passwords.
- Create passwords from custom secret sentences.
- Choose which character categories to include
  - Letters
  - Digits
  - Punctuation symbols
- Automatically generate passwords with random lengths.
- Secure randomness using Python's built-in `secrets` module.
- Input validation to prevent invalid user entries.
- No external dependencies required.
- Cross-platform support (Windows, Linux, macOS).

---

## How It Works

The program offers two modes:

### 1. Random Password Generation

The user chooses which types of characters should be included in the password:

- Letters (`a-z`, `A-Z`)
- Digits (`0-9`)
- Symbols (`!@#$|...`)

The user can either:

- Specify the desired password length.
- Let the program randomly choose a secure length.

The password is the generated using Python's module, which relies on the operating system's secure random number generator.

### 2. Secret Sentence Mode

The user enters a sentence or phrase.

The program transforms each character into alternative characters according to predefined equivalence rules.

Example:

```text
Input:
My secret sentence

Output:
MY.$3cr37.$3#t3nCe
```

Short sentences are automatically extend to improve password strength.

---

## Installation

Clone the repository

```bash
git clone https://github.com/Maheva-Christan/password-generator.git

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

You will be prompted to choose a mode:

```text
1) Random password
2) A secret sentence
3) Exit
```

### Example (Random Password)

```text
Would you want to add letters into the password [Y/N]
[Y/N]--> Y

Would you want to add digits into the password [Y/N]
[Y/N]--> Y

Would you want to add punctuation into the password [Y/N]
[Y/N]--> Y


Would you want to precise the size of the password[Y/N]:
[Y/N]--> Y
[size]--> 16

password: S?2qD*xR&@%7c2Jl

Would your want to continue to generate or stop now[Y:continue/N:stop]
[Y/N]--> Y

password: ]QF>1gY5^^(jx\|(

Would your want to continue to generate or stop now[Y:continue/N:stop]
[Y/N]--> N
```

### Example (Secret Sentence)

```text
Enter the sentence for the password

--> My favorite game

password: My*f@vORIt3_94Me
```

Type:

```text
\exit
```

to quit the program

---

## Responsible Use

This software is intended for legitimate and ethical purposes only.

Users are responsible for how generated passwords are used.

The author is not responsible for:

- Loss of accounts.
- Misuse of generated passwords.
- Unauthorized access to systems.
- Any damages resulting from improper use.

Always follow applicable laws and ethical guidelines.

---

## Limitations

Current limitations include:

- Generated passwords are not automatically saved.
- Passwords are not encrypted or stored securly.
- No password strength evaluation is included.
- No graphical user interface (GUI).
- No clipboard integration.
- Secret sentence transformations rely on predefined character mappings.

---

## Educational Purpose

This project was primarily developed for educational purposes.

Its objectives include learning and practicing:

- Python programming.
- Functions and modular code.
- Input validation.
- Exception handling.
- Secure randomness using the `secrets` module.
- String manipulation.
- Command-line interface development.

This project is part of a broader learning journey in Python and cybersecurity.

---

## Future Imporvements

Possible future improvements include:

- Export generated passwords to encrypted storage.
- Improve sentence transformation algorithms.
- Add customizable password policies.
- Allow users to create custom character mappings.
- Add support for configuration files.
- Refactor the project into multiple modules.
- Integrate this project into a larger cybersecurity toolkit.

---

## License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute this project in accordance with the license terms.

See the `LICENSE` file for more information.