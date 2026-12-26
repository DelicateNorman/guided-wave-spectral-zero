"""Negative checks. A mutated record must not pass this benchmark verifier."""
import json
from pathlib import Path
from verify import verify
data=json.loads(Path("bounds.json").read_text())
n,l,r,u=data
for test in [[n,l,r,137116],[n,29207,r,u],[n,l,29206,u],[256,l,r,u],
             [n,l,l,u],[0,l,r,u],[n,l,True,u],[n,l,r,float(u)],[n,l,r],{"n":n}]:
    try:
        verify(test)
    except ValueError:
        continue
    raise RuntimeError("accepted an invalid certificate")
print("10 negative checks passed")
