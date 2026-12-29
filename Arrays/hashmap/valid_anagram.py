def valid_anagram(t,s):
    n1=len(s)
    n2=len(t)
    hm={}
    if n1 != n2:
        return True
    for i in range(n1):
        if s[i] in hm:
            hm[s[i]] += 1
        else:
            hm[s[i]] = 1
    for j in range(n2):
        if t[i] in hm :
            hm[t[i]] -= 1
    for key in hm:
        if hm[key] == 0:
            return False
    return True
s="anagram"
t="nagaram"
print(valid_anagram(t,s))