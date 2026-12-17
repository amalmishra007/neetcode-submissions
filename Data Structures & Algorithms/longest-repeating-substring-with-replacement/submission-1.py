class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count:list[int,int]={}
        left=0
        maxfreq=0
        ans=0

        for right in range(len(s)):
            ch=s[right]
            count[ch]=count.get(ch,0)+1
            maxfreq=max(maxfreq,count[ch])

            while (right-left+1)-maxfreq >k:
                count[s[left]]-=1
                left+=1
            
            ans=max(ans,right-left+1)

        return ans


        