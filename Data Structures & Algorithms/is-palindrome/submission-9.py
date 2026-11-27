class Solution:
    def isPalindrome(self, s: str) -> bool:

        i = 0
        j = len(s)-1

        while i < j:

            if not s[i].isalnum():
                i += 1
                continue

            if not s[j].isalnum():
                j -= 1
                continue

            if s[i].lower() != s[j].lower():
                return False

            i += 1
            j -= 1

        return True



'''class Solution:
    def isPalindrome(self, s: str) -> bool:
        arr= []
        n= len(s)
        for i in range(n):
            if s[i].isalnum():
                arr.append(s[i].lower())

        m= len(arr)
        a= int(m/2)
        b= True
        for j in range(m):
            if arr[j]==arr[m-1-j]:
                b=1
            else:
                b=0
                break

        return bool(b)



  
        arr = []
        
        for i in range(len(s)):
            if s[i].isalnum():
                arr.append(s[i].lower())

        m = len(arr)

        for j in range(m // 2):
            if arr[j] != arr[m - 1 - j]:
                return False

        return True
        '''