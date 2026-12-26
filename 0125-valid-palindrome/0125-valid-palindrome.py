class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        s1=""
        for i in range(len(s)):
            if s[i].isalnum():
                s1=s1+s[i]
        rev = s1[-1::-1]      
        if s1==rev:
            return True
        else :
            return False    
