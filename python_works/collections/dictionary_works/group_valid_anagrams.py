

# {listen:silent,act:cat,post:stop,earth:heart}

words = ["listen","act","post","earth","silent","cat","stop","heart"]

anagram_dictionary ={}
 
for word in words :

    sorted_word = "".join(sorted(word))

    if sorted_word not in anagram_dictionary :

        anagram_dictionary[sorted_word] = [word]

    else :
        
        
        anagram_dictionary[sorted_word].append(word)

print(anagram_dictionary)



#words = ["listen","act","post","earth","silent","cat","stop","heart"]


# anagrams ={}
# seen = []

# for w in words:

#     seen = w
#     i = 1

#     for o in words[i:] :
        


#         if sorted(w) == sorted(o) and str(sorted(o)) not in seen:
#             anagrams[w] = o
#             seen += [str(sorted(o))]

#             break
    


#     i +=1



# print(anagrams)


    



