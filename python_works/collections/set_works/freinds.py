

all_users = {"sachin","dravid","kohli","laxman","ganguly","dhruvin","dhoni","zaheer"}

sachin_friends = {"dravid","kohli","laxman","zaheer"}

suggestions = all_users.difference(sachin_friends)

suggestions.remove("sachin")
print(suggestions)



#mutual firends

yuvi_friends ={"laxman","ganguly","dhoni","zaheer"}

mutual_sachin_yuvi = yuvi_friends.intersection(sachin_friends)
print(mutual_sachin_yuvi)


#symmetric_difference    
#  a union b - a intersection b

st1 = {10,20,30,20}
st2 = {100,10,200,20,300}

symmetric_diff =st1.symmetric_difference(st2)
print(symmetric_diff)


# dijoint intersection of two sets will be none

st1 ={10,20,30,40}
st2= { 10,20,30}
print(st1.isdisjoint(st2))