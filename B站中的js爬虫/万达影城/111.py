import json 
m=[{"city": "北京"},{'name':'北京老爷'}]
t = json.dumps(m)
print(type(t))
print(t)
n = json.loads(t)
print(type(n))
print(n)