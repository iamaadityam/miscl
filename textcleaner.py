def clean(s):
    s = s.strip()
    s = s.lower()
    cleaned =""
    for ch in s:
        if ('a' <= ch <= 'z') or ('0' <= ch <= '9') :
            cleaned = cleaned + ch
    print(cleaned)
    
s = input("")
clean(s)