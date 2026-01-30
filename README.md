# KeePass-Headless-Cracker
### Fast, GUI-less, and reliable brute-force for .kdbx databases

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](https://opensource.org/licenses/MIT)
[![Pentest](https://img.shields.io/badge/Security-RedTeaming-red)](#)

---

## Why this exists?
During penetration tests or CTFs, you often find KeePass databases (`.kdbx`) on headless Linux servers. Standard tools like `keepassxc-cli` often crash in SSH sessions with the following error:

> `Could not find the Qt platform plugin "offscreen"`

This tool uses the `pykeepass` library to interact with the database **directly in memory**. 



### Key Features
* **100% Headless:** Zero dependencies on GUI libraries (Qt/X11/Wayland).
* **Modern Encryption:** Full support for KDBX4 and Argon2.
* **Auto-Loot:** Automatically dumps all stored credentials once the master password is found.
* **Stable:** Handles large wordlists without process-spawning overhead.

---

## Installation

1. **Install Python Engine:**
   ```bash
   pip install pykeepass --break-system-packages
2. **Clone and Prepare:**
   ```bash
   git clone https://github.com/str1keboo/KeePass-Headless-Cracker.git
   cd KeePass-Headless-Cracker
   chmod +x crack.py

### Usage
  **Use the command-line flags to specify your target database and wordlist:**
    ```bash
    python3 crack.py -d {FILENAME}.kdbx -w {FILENAME}.txt

### Options
    -d, --database	Path to the .kdbx file
    -w, --wordlist	Path to the password list
    -k, --keyfile	(Optional) Path to a .key file

### Logic Flow
* **The script follows a standard cryptographic derivation path to attempt decryption without triggering GUI prompts:**
* **Read Wordlist: Opens the file with latin-1 to avoid crash on special chars.**
* **Key Derivation: Passes the string to pykeepass for Argon2/AES processing.**
* **Validation: If the checksum matches, the database object is initialized.**
* **Extraction: Iterates through all groups and entries to print plaintext credentials.**

