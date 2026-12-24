
#!/usr/bin/env python3
"""
Automated tests for pyTOTP.

Tests based on RFC 6238 Appendix B.
Uses Python's standard unittest framework.
"""

import unittest
import pytotp


class TestTOTP(unittest.TestCase):

    # RFC 6238 test secret: ASCII "12345678901234567890"
    SECRET_SHA1 = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"

    # RFC 6238 test secret: ASCII "12345678901234567890123456789012"
    SECRET_SHA256 = (
        "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"
        "GEZDGNBVGY3TQOJQGEZA"
    )

    # RFC 6238 test secret: ASCII "1234567890123456789012345678901234567890123456789012345678901234"
    SECRET_SHA512 = (
        "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"
        "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"
        "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"
        "GEZDGNA"
    )

    def check_vector(self, secret, algorithm, timestamp, expected):
        """Check one RFC 6238 test vector."""

        key = pytotp.decode_secret(secret)

        original_time = pytotp.time.time

        try:
            pytotp.time.time = lambda: timestamp
            result = pytotp.generate_totp(key, algorithm)
        finally:
            pytotp.time.time = original_time

        self.assertEqual(result, expected)

    def test_sha1(self):
        self.check_vector(
            self.SECRET_SHA1,
            __import__("hashlib").sha1,
            59,
            "94287082"[-6:]
        )

    def test_sha256(self):
        self.check_vector(
            self.SECRET_SHA256,
            __import__("hashlib").sha256,
            59,
            "46119246"[-6:]
        )

    def test_sha512(self):
        self.check_vector(
            self.SECRET_SHA512,
            __import__("hashlib").sha512,
            59,
            "90693936"[-6:]
        )

    def test_invalid_secret(self):
        with self.assertRaises(ValueError):
            pytotp.decode_secret("NOT A VALID KEY!")

    def test_empty_secret(self):
        with self.assertRaises(ValueError):
            pytotp.decode_secret("")

    def test_six_digit_output(self):
        key = pytotp.decode_secret(self.SECRET_SHA1)
        code = pytotp.generate_totp(key, __import__("hashlib").sha1)

        self.assertEqual(len(code), 6)
        self.assertTrue(code.isdigit())


if __name__ == "__main__":
    unittest.main(verbosity=2)
