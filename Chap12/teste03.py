'''
Significados:
- L: letra.
- u: letra maiúscula.
- 1: letra minúscula.
- P: pontuação.
- o: outra categoria de pontuação.

Saída:
Lu
L1
Po
'''

import unicodedata

print(unicodedata.category("A"))
print(unicodedata.category("a"))
print(unicodedata.category("."))
