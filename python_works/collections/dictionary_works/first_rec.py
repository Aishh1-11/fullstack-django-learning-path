text = "ababc"
ch_count = {}

for ch in text:
    if ch in ch_count:
        print(ch)
        break
    else:
        ch_count[ch] = 1
    