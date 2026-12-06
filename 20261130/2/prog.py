import sys

text = sys.stdin.read()
raw = text.encode("latin1", errors="replace")
fixed = raw.decode("cp1251", errors="replace")
sys.stdout.write(fixed)
