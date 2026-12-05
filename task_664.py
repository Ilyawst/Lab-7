def sort_text(text):
    sorted_letters = sorted(text, key=str.lower)
    print(''.join(sorted_letters))

word = input('Enter text: ')
sort_text(word)
