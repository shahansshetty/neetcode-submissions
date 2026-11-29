
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        
        l,h=0,len(s1)-1
        while h<len(s2):
            s1_temp="".join(sorted(s1))
            s2_temp="".join(sorted(s2[l:h+1]))
            # print(s1_temp,s2_temp)
            if s1_temp==s2_temp:
                return True
            l+=1
            h+=1
        return False


