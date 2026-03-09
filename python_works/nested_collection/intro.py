"""
nested collection => collection inside collection
[] => list
() => tuple
{1,2} => set
{k:v} => dictionary

"""

"""
data = [
        [],
        [],
        [],
        []
        ]

        // list of list

"""

"""
data = [
       {k:v},
       {k:v,k:v},
       {k:v}
]

// list of dictionary

"""

students_details = [
    {"id":1,"name":"aifin","qualification":"bca","college":"tms","year":2025},
    {"id":2,"name":"aibin","qualification":"btech","college":"jkd","year":2025},
    {"id":3,"name":"anmin","qualification":"bca","college":"tlss","year":2025},
    {"id":4,"name":"ailsin","qualification":"bsc","college":"asms","year":2024},
    {"id":5,"name":"fgfin","qualification":"bca","college":"tms","year":2025},
]

all_st_name = {st.get("name") for st in students_details}
print(all_st_name)

all_st_college = {st.get("college") for st in students_details}
print(all_st_college)

bca_students = {st.get("name") for st in students_details if st.get("qualification") == "bca"}
print(bca_students)
