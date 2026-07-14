# dynamic typing
x = 42
print("x = ",x,"\nType(x) = ",type(x))

x = "Ishan"
print("x = ",x,"\nType(x) = ",type(x))

tup = {'apple', 'banana', 'cherry'}
print(tup[1])
# tup.append(4)

s = "Ishan"
l = [1,2,3]

print("before modification:")
print(l)
print(s)
print(id(l))
print(id(s))

l.append(4)
s+='r'

print("after modification:")
print(l)
print(s)
print(id(l))
print(id(s))

def reveseString(s)->str:
    ans = ""
    for i in range(len(s)-1,-1,-1):
        ans+=s[i]
    return ans

def countVowel(s)->int:
    count = 0
    s_low = s.lower()
    for ch in s_low:
        if ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u':
            count+=1
    return count

def isAnagram(s1, s2)->bool:
    if len(s1)!=len(s2):
        return False
    mpp = {}
    
    for c in s1:
        if c in mpp:
            mpp[c]+=1
        else:
            mpp[c]=1
    
    for c in s2:
        if c not in mpp:
            return False
        mpp[c]-=1
        if mpp[c]<0:
            return False
        
    return True

s2 = "rIshanz"
print(isAnagram(s2,s))
print(countVowel(s2))
print(reveseString(s2))
        

