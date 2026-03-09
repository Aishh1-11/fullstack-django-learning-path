

def is_anagram_text(word1,word2):

    is_anagram = False

    if sorted(word1.lower()) == sorted(word2.lower()):
        is_anagram = True
         
    return is_anagram



print(is_anagram_text("listen","Sioet"))




 
        
