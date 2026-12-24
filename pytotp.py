
#!/usr/bin/env python3
"""
pyTOTP - Lightweight, offline, general-purpose authenticator.

Python standard library only.
Secrets are entered manually and never saved to disk.
"""

import base64
import binascii
import hashlib
import hmac
import struct
import time
import getpass
import sys


ALGORITHMS = {
    "1": ("SHA-1", hashlib.sha1),
    "2": ("SHA-256", hashlib.sha256),
    "3": ("SHA-512", hashlib.sha512),
}


def decode_secret(secret):
    """Validate and decode a Base32 setup key."""

    secret = secret.strip().replace(" ", "").replace("-", "").upper()

    if not secret:
        raise ValueError("No setup key was entered.")

    padding = "=" * ((8 - len(secret) % 8) % 8)

    try:
        key = base64.b32decode(secret + padding, casefold=True)
    except (ValueError, binascii.Error):
        raise ValueError("Invalid Base32 setup key.")

    if not key:
        raise ValueError("The setup key is empty.")

    return key


def generate_totp(key, algorithm):
    """Generate a six-digit TOTP code."""

    counter = int(time.time()) // 30
    message = struct.pack(">Q", counter)

    digest = hmac.new(key, message, algorithm).digest()

    offset = digest[-1] & 0x0F
    binary = struct.unpack(">I", digest[offset:offset + 4])[0]
    binary &= 0x7FFFFFFF

    return f"{binary % 1000000:06d}"


def main():
    print("\npyTOTP - Python Two-Factor Authenticator")
    print("----------------------------------------")
    print("Offline authentication code generator")
    print("No setup keys or codes are saved.\n")

    try:
        print("Select authentication algorithm:")
        print("1. SHA-1   (standard compatibility)")
        print("2. SHA-256")
        print("3. SHA-512")

        choice = input("\nSelection [1]: ").strip() or "1"

        if choice not in ALGORITHMS:
            print("Invalid selection.")
            return

        name, algorithm = ALGORITHMS[choice]

        secret = getpass.getpass("\nEnter your Base32 setup key: ")
        key = decode_secret(secret)
        del secret

        print(f"\nUsing {name} (six-digit codes, 30-second period).")
        print("Press Ctrl+C to quit.\n")

        while True:
            now = time.time()
            remaining = 30 - (int(now) % 30)
            code = generate_totp(key, algorithm)

            sys.stdout.write(
                f"\rAuthentication code: {code}   "
                f"Valid for: {remaining:2d} seconds   "
            )
            sys.stdout.flush()

            time.sleep(1)

    except ValueError as error:
        print(f"\nError: {error}")

    except (KeyboardInterrupt, EOFError):
        print("\n\nThank you for using pyTOTP.")


if __name__ == "__main__":
    main()
