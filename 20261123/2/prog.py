class Num:

    def __set_name__(self, owner, name):
        self.attr = f"_{name}"

    def __get__(self, obj, cls):
        if obj is None:
            return self
        return getattr(obj, self.attr, 0)

    def __set__(self, obj, value):
        if hasattr(value, "real"):
            val = value
        elif hasattr(value, "__len__"):
            val = len(value)
        setattr(obj, self.attr, val)


if __name__ == "__main__":
    import sys
    exec(sys.stdin.read())
