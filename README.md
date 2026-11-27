<div align="center">

# 🔐 Caesar Cipher in Python

**A simple, beginner-friendly command-line tool to encrypt and decrypt text using one of the oldest ciphers in history.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Type](https://img.shields.io/badge/type-CLI-blue)
![Level](https://img.shields.io/badge/level-beginner-orange)

</div>

---

## 📖 Table of Contents

- [About](#-about)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [Code Structure](#-code-structure)
- [Security Note](#-security-note)
- [Ideas for Improvement](#-ideas-for-improvement)

---

## 🏛️ About

The **Caesar cipher** is a classic substitution cipher named after Julius Caesar, who reportedly used it to protect his military messages. Each letter in the message is replaced by another letter a fixed number of positions down the alphabet.

This project is a clean Python implementation of that idea, built with plain functions and no external libraries, which makes it a great starting point for learning about **cryptography basics**, **string manipulation**, and **modular arithmetic**.

---

## ✨ Features

- 🔒 **Encrypt** any message with a custom shift key
- 🔓 **Decrypt** messages back to plaintext
- 🔡 **Preserves letter case**: uppercase stays uppercase, lowercase stays lowercase
- 🔣 **Keeps non-letters intact**: digits, spaces, and symbols are left unchanged
- 🔁 **Wrap-around support**: shifting past `Z` loops back to `A`
- ➖ **Handles large and negative keys** thanks to modulo arithmetic
- 🛡️ **Input validation** for the shift key and the mode choice
- 📦 **Zero dependencies**: only the Python standard library

---

## 🧠 How It Works

Each letter is converted to a number from `0` to `25`, shifted by the key `k`, and converted back to a letter.

| Operation | Formula |
|-----------|---------|
| Encrypt   | `E(x) = (x + k) mod 26` |
| Decrypt   | `D(x) = (x - k) mod 26` |

**Example with a shift key of 3:**

```
Plain alphabet : A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
Cipher alphabet: D E F G H I J K L M N O P Q R S T U V W X Y Z A B C
```

So `HELLO` becomes `KHOOR`.

---

## 🚀 Getting Started

### Prerequisites

- [Python 3](https://www.python.org/downloads/) installed on your machine

Check your version:

```bash
python --version
```

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/caesar-cipher.git

# Move into the project folder
cd caesar-cipher
```

> 💡 Replace `your-username` with your actual GitHub username.

---

## 🎮 Usage

Run the program:

```bash
python caesar_cipher.py
```

### Example: Encrypting

```
Choose mode - (E)ncrypt or (D)ecrypt: E
Enter your message: Hello, World!
Enter shift key (e.g. 3): 3
Encrypted message: Khoor, Zruog!
```

### Example: Decrypting

```
Choose mode - (E)ncrypt or (D)ecrypt: D
Enter your message: Khoor, Zruog!
Enter shift key (e.g. 3): 3
Decrypted message: Hello, World!
```

### Using it as a module

You can also import the functions into your own projects:

```python
from caesar_cipher import encrypt, decrypt

secret = encrypt("Python is fun!", 5)
print(secret)                # Udymts nx kzs!
print(decrypt(secret, 5))    # Python is fun!
```

---

## 🗂️ Code Structure

| Function | Purpose |
|----------|---------|
| `shift_character(character, shift_amount)` | Shifts a single character. Letters are shifted with wrap-around, everything else is returned unchanged. |
| `encrypt(plaintext, shift_key)` | Loops through the plaintext and shifts every character forward. |
| `decrypt(ciphertext, shift_key)` | Loops through the ciphertext and shifts every character backward (negative key). |
| `main()` | Handles user input, validates it, and runs the chosen operation. |

**Key constant:**

- `ALPHABET_SIZE = 26`: the number of letters used for the modulo wrap-around.

**Project layout:**

```
caesar-cipher/
├── caesar_cipher.py   # Main program
└── README.md          # You are here
```

---

## ⚠️ Security Note

The Caesar cipher is **for learning and fun only**. It is **not secure** for protecting real data: there are only 25 possible keys, so it can be broken instantly with a brute-force attack or simple frequency analysis. For real-world encryption, use modern, well-tested algorithms such as **AES** through trusted libraries.

---

## 🔮 Ideas for Improvement

- [ ] Add a **brute-force mode** that tries all 25 shifts
- [ ] Support **file input and output**
- [ ] Add a **graphical interface** (Tkinter or a web app)
- [ ] Write **unit tests** with `unittest` or `pytest`
- [ ] Extend to the **Vigenère cipher**

---

<div align="center">

⭐ If you found this project helpful, consider giving it a star! 
i-it's not like i like you or something. humph >/////<

</div>
