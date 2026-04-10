s=[12,4,1,13,89,90,133,87]
s.sort()
print(s)
target=int(input("enter the target"))
start=0
end=len(s)-1
for i in range(0,len(s)-1):
    if s[start]+s[end]==target:
        break
    elif s[start]+s[end]>target:
        end+=-1
    else:
        start+=1
print(f"pair={[s[start],s[end]]},index={start+1,end+1}")