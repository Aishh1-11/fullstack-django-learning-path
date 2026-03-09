text = "the five boxing wizards jump quickly "
text = text.lower()

alphabets = "abcdefghijklmnopqrstuvwxyz"
is_pangram = True

for ch in alphabets:
    if ch not in text:
        is_pangram = False
        break


if is_pangram:
    print("Pangram sentence")
else:
    print("Not a pangram sentence")
