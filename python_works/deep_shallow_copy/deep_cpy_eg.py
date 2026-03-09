from copy import deepcopy

basith = [
    ["tea","puttu"],
    ["biriyani","lime"],
    ["tea"],
    ["friedrice"]
]


renjith = deepcopy(basith)

print(renjith)

renjith[0][0] = "coffee"
print(renjith)
print(basith)