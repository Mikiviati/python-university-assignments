class ctype(type):
    @classmethod
    def __prepare__(metacls, name, bases, **kwds):
        print(("prepare", name, bases, kwds))
        return super().__prepare__(name, bases, **kwds)

    def __new__(metacls, name, parents, ns, **kwds):
        print(("new", metacls, name, parents, ns, kwds))
        return super().__new__(metacls, name, parents, ns)

    def __init__(cls, name, parents, ns, **kwds):
        print(("init", cls, parents, ns, kwds))
        return super().__init__(name, parents, ns)

    def __call__(cls, *args, **kwargs):
        print(("call", cls, args, kwargs))
        return super().__call__(*args, **kwargs)
    

class C(int, metaclass=ctype, parameter="See me"):
    field = 42


print("Create an instance:")
c = C("100500", base=16)
print(c, c % 256, type(c), type(c % 256))

class final(type):
    def __new__(metacls, name, parents, namespace):
        for cls in parents:
            if isinstance(cls, final):
                raise TypeError(f"{cls.__name__} is final")
        return super().__new__(metacls, name, parents, namespace)
class E(metaclass=final): pass
class C: pass
class A(C, E): pass


class sole(type):
    def __new__(metacls, name, bases, namespace, **kwds):
        if len(bases) > 1:
            raise TypeError("Cannot have more than one parent")
        
        return super().__new__(metacls, name, bases, namespace, **kwds)


class C(metaclass=sole):
    pass
class D(C): pass
class E(C, int): pass
class E(D, int): pass
