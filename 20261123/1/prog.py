def objcount(cls):
    cls.counter = 0
    orig_init = cls.__init__
    orig_del = getattr(cls, "__del__", None)

    def __init__(self, *args, **kwargs):
        cls.counter += 1
        orig_init(self, *args, **kwargs)

    def __del__(self):
        cls.counter -= 1
        if orig_del:
            orig_del(self)

    cls.__init__ = __init__
    cls.__del__ = __del__
    return cls


if __name__ == "__main__":
    import sys
    exec(sys.stdin.read())
