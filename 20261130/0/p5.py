import pickle
s = {1, 2, 3, 4}
t = pickle.dumps(s)
print(t)
del s
new_s = pickle.loads(t)
print(new_s)


t = pickle.dumps(new_s, protocol=0)
print(t)
