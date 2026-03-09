
words = words = ["hai","hello","hai","goodmorning","good"]

# words in uppercase
upper_words = [w.upper() for w in words]
print(upper_words)


#create a new dictionary from words 
#set word as key and value as legth of that word

word_dictionary = {w:len(w) for w in words}
print(word_dictionary)
