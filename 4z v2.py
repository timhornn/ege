from itertools import *

k = 0
for x in product('ЛОДКА', 'ЛОДКА', 'ЛОДКА', 'ЛОДКА'):
    s = ''.join(x)
    if s.count('О') >= 2:
        k += 1

print(k)