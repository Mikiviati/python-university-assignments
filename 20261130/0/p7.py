import random
import struct


seq = [(random.random(), bytes(random.sample(range(256), 3)), random.randrange(10000)) for i in range(10)]


for i, item in enumerate(seq):
    print(f"{i+1:2d}. {item}")


with open('triples.bin', 'wb') as f:
    for f_val, b_val, i_val in seq:
        f.write(struct.pack('f3si', f_val, b_val, i_val))



with open('triples.bin', 'rb') as f:
    for i in range(10):

        data = f.read(12)
        if data:
            f_val, b_val, i_val = struct.unpack('f3si', data)
            print(f"{i+1:2d}. float: {f_val:.6f}, bytes: {b_val}, int: {i_val}")
