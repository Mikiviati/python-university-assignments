import struct
import sys

header = sys.stdin.buffer.read(44)
if len(header) < 44:
    print("NO")
else:
    riff, size, wave, fmt, _, fmt_type, channels, rate, _, _, bits, data_tag, data_size = (
        struct.unpack("<4sI4s4sIHHIIHH4sI", header)
    )
    if riff == b"RIFF" and wave == b"WAVE" and fmt == b"fmt " and data_tag == b"data":
        print(
            f"Size={size}, Type={fmt_type}, Channels={channels}, "
            f"Rate={rate}, Bits={bits}, Data size={data_size}"
        )
    else:
        print("NO")
