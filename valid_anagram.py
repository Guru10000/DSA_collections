def is_anagram(s, t):
    if len(s) != len(t):
        return False
    
    count = {}
    
    for char in s:
        count[char] = count.get(char, 0) + 1
    for char in t:
        if char not in count:
            return False
        
        count[char] -= 1
        if count[char]< 0:
            return False
    return True

s = [1,2,3,4,2,3,7]
t = [2,1,2,3,3,4,7]

print(is_anagram(s, t))