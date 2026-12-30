from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)

        m=1

        for key,value in freq.items():
            if value==1 and m==k:
                return key
            elif value==1:
                m+=1
        
        return ""