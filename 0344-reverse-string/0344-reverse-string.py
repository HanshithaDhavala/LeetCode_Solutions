class Solution:
    def reverseString(self, s: list[str]) -> None:
        def extra(left:int,right:int)->None:
            if left >= right:
                return
            s[left],s[right] = s[right],s[left]
            extra(left+1,right-1)
            return s
        return extra(0,len(s)-1)

        """
        Do not return anything, modify s in-place instead.
        """
        