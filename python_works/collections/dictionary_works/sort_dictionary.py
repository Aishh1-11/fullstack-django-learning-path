marks = {"java" : 75, "javascript":50,"asp":80,"python":60}

#sort this dictionary with rexpect to value



sorted_dic = sorted(marks,reverse=True,key = marks.get)
print(sorted_dic)
    