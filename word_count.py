s="I Love python and I Love safety but I also Love c++"
t=s.split()
hash_dict={}
for ch in t:
    hash_dict[ch]=hash_dict.get(ch,0)+1
for key in hash_dict:
    print(f"{key}={hash_dict[key]}")