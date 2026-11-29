class Vowel:
    __slots__ = tuple("aeiouy")
    answer = 42

    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)

    @property
    def full(self):
        return all(hasattr(self, k) for k in self.__slots__)

    @full.setter
    def full(self, value):
        pass

    def __str__(self):
        return ", ".join(f"{k}: {getattr(self, k)}" for k in self.__slots__ if hasattr(self, k))


if __name__ == "__main__":
    import sys
    exec(sys.stdin.read())
