from random import randint

print('Welcome to the dice roller!')
print('Available dice: 4, 6, 8, 10, 12, 20')

sides = int(input('Which dice would you like?: '))

if sides == 4 or sides == 6 or sides == 8 or sides == 10 or sides == 12 or sides == 20:
    result = randint(1, sides)
    print(f'You rolled a d{sides}: {result}')
else:
    print('That is not a valid die...')