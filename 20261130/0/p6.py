import pickle

class SerCls:
    def __init__(self, lst, dct, num, st):
        self.lst = lst
        self.dct = dct
        self.num = num
        self.st = st
    
    def __str__(self):
        return f"SerCls(lst={self.lst}, dct={self.dct}, num={self.num}, st='{self.st}')"


ser = SerCls([1, 2, 3], {'a': 10, 'b': 12}, 7, 'Hello')

print(ser)

serialized_data = pickle.dumps(ser)

del ser

ser1 = pickle.loads(serialized_data)

print(ser1)


saved_serialized_data = serialized_data

del SerCls
del ser1


class SerCls:
    def __init__(self, lst, dct, num, st):
        self.lst = lst
        self.dct = dct
        self.num = num
        self.st = st
    
    def __str__(self):
        return f"SerCls(lst={self.lst}, dct={self.dct}, num={self.num}, st='{self.st}')"


ser2 = pickle.loads(saved_serialized_data)

print(ser2)

saved_serialized_data2 = serialized_data

del SerCls
del ser2

class SerCls:
    pass


ser3 = pickle.loads(saved_serialized_data2)
print(ser3)
print(ser3.lst)
