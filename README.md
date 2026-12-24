# pyTOTP – Python Two-Factor Authenticator

**A simple, privacy-focused, offline TOTP authenticator written in Python.**

## Your secret stays yours.

**No setup keys or authentication codes are saved.**

The user manually enters the setup key whenever authentication is required.

pyTOTP does not store authentication secrets between sessions. No authenticator app, browser extension, cloud account or internet connection is required to generate codes.

## Features

- Generates six-digit Time-based One-Time Passwords (TOTP).
- Supports SHA-1, SHA-256 and SHA-512 algorithms.
- Uses a standard 30-second authentication period.
- Works offline.
- No external Python packages required.
- Simple terminal-based interface.
- Designed with privacy and user control in mind.

## Requirements

- Linux or another operating system with Python 3.
- Python standard library only.

## Installation

Download or clone the repository:

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/pyTOTP.git
cd pyTOTP
```

Run the application:

```bash
python3 pytotp.py
```

## Usage

1. Select the required authentication algorithm.
2. Enter your Base32 setup key.
3. pyTOTP generates a six-digit authentication code.
4. Enter the code into the service requesting authentication.

The application does not save the setup key or generated authentication code.

## Testing

Run the included unit tests:

```bash
python3 -m unittest -v test_pytotp.py
```

The test suite includes RFC 6238 test vectors for SHA-1, SHA-256 and SHA-512, as well as input validation and six-digit output verification.

## Security and Privacy

pyTOTP is designed to minimize the persistence of sensitive authentication information.

- Setup keys are entered manually.
- Setup keys are not written to files by the application.
- Generated authentication codes are not stored.
- No network connection is required.
- No third-party Python packages are needed.

**Important:** Users should protect their original TOTP setup key. Anyone possessing that key may be able to generate valid authentication codes.

pyTOTP does not replace the need to retain any recovery codes or backup authentication arrangements provided by the service being protected.

## Licence

## Development Acknowledgement

pyTOTP was developed by Dan with substantial programming, debugging and documentation assistance from OpenAI's ChatGPT.

## Licence

pyTOTP is released under the MIT Licence. See the [LICENSE](LICENSE) file for details.

Copyright (c) 2026 Dan.
