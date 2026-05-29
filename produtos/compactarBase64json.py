import json, gzip, base64
with open("distances.json","rb") as f:
    raw = f.read()
comp = gzip.compress(raw)
b64 = base64.b64encode(comp).decode()
print(b64)   # copie essa string e cole em EMBEDDED_DISTANCES_B64 no script