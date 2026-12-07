import inspect

class CheckedBox:
    a: int

    def __init__(self, val):
        annotations = inspect.get_annotations(self.__class__)
        expected_type = annotations.get('a')

        if not isinstance(val, expected_type):
            raise TypeError(expected_type.__name__, type(val).__name__)
        self.a = val
try:
    box1 = CheckedBox(123)
    print(box1.a)
except TypeError as e:
    print(e)

try:
    box2 = CheckedBox("некоторая строка")
    print(box2.a)
except TypeError as e:
    print(e)
