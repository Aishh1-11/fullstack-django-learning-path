


def pangram(word):
    flag = True
    alphabets = "abcdefghijklmnopqrstuvwxyz"
    # word = word.lower()
    for ch in alphabets:
        if ch not in word.lower():
            flag = False
            return flag
    return flag


print(pangram("The quick brown fox jumps over the lazy dog"))