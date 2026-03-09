

def merge_string(word1,word2):
    result = ""

    for i in range(len(word1)):

        result += word1[i]
        result += word2[i]
    
    

    return result



print(merge_string("ABCD","PQRS"))