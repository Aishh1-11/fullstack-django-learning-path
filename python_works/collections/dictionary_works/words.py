text = "hello hai hello hai good morning good evening"

#display most frequent word

words = text.split()
word_count = {}

for word in words :
    if word in word_count:
        word_count[word] += 1

    else :
        word_count[word] = 1

print(word_count)

sorted_word = sorted(word_count,reverse=True,key=word_count.get)
print(sorted_word)