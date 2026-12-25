Both `InputStream` and `Reader` are abstract `java.io` input superclasses differing in the data unit they read.

| Feature | `InputStream` | `Reader` |
|---|---|---|
| Data unit | 8-bit raw byte (`0`–`255`) | 16-bit Unicode char (`0`–`65535`) |
| Target data | Images, audio, binary records | Plain text, CSV, config files |
| Encoding | None; transfers raw bytes | Decodes bytes via character encoding |
| `read()` output | Byte value or `-1` | Character code or `-1` |

Use `InputStream` for binary data that must remain unchanged, and `Reader` for text requiring character encoding.
