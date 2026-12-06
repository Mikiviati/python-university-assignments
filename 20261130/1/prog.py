import sys

data = sys.stdin.buffer.read()
if data:
    n = data[0]
    tail = data[1:]
    length = len(tail)
    parts = [
        tail[round(i * length / n) : round((i + 1) * length / n)]
        for i in range(n)
    ]
    parts.sort()
    sys.stdout.buffer.write(data[:1] + b"".join(parts))
