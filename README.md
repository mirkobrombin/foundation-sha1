# sha1

The SHA-1 digest for Foundation programs that must speak with protocols that ask for it, such as WebSocket, Git and codes of one use. It is
written in Foundation alone, so it works on every target.

**SHA-1 is broken.** Anyone can make two files with the same digest. Do not use it for signatures, passwords or to keep out
changed files: take `sha2` or `blake3`.

- `Sum` returns the digest of data that is all there.
- `New` starts a digest of data that comes in parts: `Write` adds one and `Sum` returns the digest so far.
- `Hmac` returns the code of a message under a key. Compare codes with `bytes.ConstantTimeEqual`.

## Use

```
dependency sha1 ^0.1.0 registry foundation
```

```foundation
import sha1
import std.bytes

fn signature(key bytes.Bytes, message String) own bytes.Bytes {
    sha1.Hmac(key, bytes.FromText(message))
}
```

The tests compare 145 digests and codes with those of Python, written by `gen/main.py`.

## License

MIT OR Apache-2.0.
