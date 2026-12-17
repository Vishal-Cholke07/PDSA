s ="Nitin"

def isPalindrome(s,left,right):

    while left<=right:
        if s[left] != s[right]:
            return False
        left+=1
        right-=1
            
    return True

print(isPalindrome(s,0,len(s)-1))
