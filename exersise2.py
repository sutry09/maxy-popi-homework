def new_string(hello):
    x = 'these letters are uppercase: '
    for letter in hello:
        if letter.isupper():
            x = x + letter
    return x
print(new_string('AppLE'))

