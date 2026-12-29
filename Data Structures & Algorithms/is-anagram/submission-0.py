class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)):
            return False
        count1={}
        count2={}
        for i in s:
            count1[i]=0
        for i in s:
            count1[i]=count1[i]+1
        for i in t:
            count2[i]=0
        for i in t:
            count2[i]=count2[i]+1
        return (count1==count2)