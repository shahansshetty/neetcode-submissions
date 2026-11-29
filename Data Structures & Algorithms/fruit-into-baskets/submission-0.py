class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        if len(fruits)<2:
            return 1
        
        d={}
        l,h,longest=0,0,0

        while h<len(fruits):
            if fruits[h] not in d:
                d[fruits[h]]=0
            d[fruits[h]]+=1

            while len(d)>2:
                d[fruits[l]]-=1
                if d[fruits[l]]==0:
                    del d[fruits[l]]
                l+=1
            h+=1
            longest=max(longest,h-l)        
        return longest