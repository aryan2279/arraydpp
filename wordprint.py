def wordPattern(pattern, s):
    words = s.split()
    if len(pattern) != len(words):
        return False
    
    char_map = {}
    word_map = {}
    
    for c, w in zip(pattern, words):
        if c in char_map and char_map[c] != w:
            return False
        if w in word_map and word_map[w] != c:
            return False
        char_map[c] = w
        word_map[w] = c
    return True

print(wordPattern("abba", "dog cat cat dog"))  
