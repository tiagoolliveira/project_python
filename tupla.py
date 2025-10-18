from random import randint

números = (randint(1,10), randint(1,10), randint(1,10), randint(1,10), randint(1,10),)
print(números)
print("Os valores sorteados foram:")
for c in números:
    print(f'{c}', end=' ')
print(f"O maior valor sorteado foi {max(números)}")
print(f"O menor valor sorteado foi {min(números)}")
    