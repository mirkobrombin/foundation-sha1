"""Writes testdata/python.txt: size, digest and code of samples."""

import hashlib
import hmac

SIZES = [*range(0, 140), 255, 256, 1000, 4095, 65537]


def sample(size):
    return bytes((at * 7 + size) % 256 for at in range(size))


with open("testdata/python.txt", "w") as out:
    for size in SIZES:
        data, key = sample(size), sample(size % 200)
        digest = hashlib.sha1(data).hexdigest()
        code = hmac.new(key, data, "sha1").hexdigest()
        print(size, digest, code, file=out)
