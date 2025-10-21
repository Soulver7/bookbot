import sys

def num_words():
    with open(sys.argv[1]) as f:
        text = f.read()
    words = text.split()
    return len(words)
    
def char_count():
    count = {}
    with open(sys.argv[1]) as f:
        text = f.read()
    text_l = text.lower()
    for char in text_l:
        if char in count:
            count[char] += 1
        else:
            count[char] = 1
    return count

def sort_char_count(dicts):
    return dicts["num"]

def pretty_char_count():
    sorted_dicts = []
    count = char_count()
    for char in count:
        dicts = {"char": char, "num": count[char]}
        sorted_dicts.append(dicts)
    sorted_dicts.sort(reverse=True, key=sort_char_count)
    return sorted_dicts






        
