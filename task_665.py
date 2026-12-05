def sort_reverse(text):
    letters = sorted(text, key=str.lower)
    print(''.join(letters[::-1]))

word = input('Enter text: ')
sort_reverse(word)
