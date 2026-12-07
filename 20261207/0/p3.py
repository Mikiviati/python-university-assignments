class Singleton(type):
    _instance = None
    def __call__(cls, *args, **kw):
        if cls._instance is None:
             cls._instance = super().__call__(*args, **kw)
        return cls._instance

class S(metaclass=Singleton):
    A = 3
s, t = S(), S()
s.newfield = 100500
print(f"{s.newfield=}, {t.newfield=}")
print(f"{s is t=}")


class Doubeleton(type):
    def __call__(cls, *args, **kw):
        if not hasattr(cls, '_instances'):
            cls._instances = []
            cls._current_index = 0

        if len(cls._instances) < 2:
            new_instance = super().__call__(*args, **kw)
            cls._instances.append(new_instance)
            return new_instance
        else:
            instance_to_return = cls._instances[cls._current_index]
            cls._current_index = (cls._current_index + 1) % 2
            return instance_to_return

class C(metaclass=Doubeleton): pass

print(*(C() for i in range(7)), sep="\n")
