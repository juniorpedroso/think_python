'''
Significados:
- L: letra.
- u: letra maiúscula.
- P: pontuação.
- o: outra categoria de pontuação.

Saída:
Lu
Po
'''

import unicodedata

print(unicodedata.category("A"))
print(unicodedata.category("."))
