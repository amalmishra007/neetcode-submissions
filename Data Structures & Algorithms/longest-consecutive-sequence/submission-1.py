class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        groups:list[list[int]]=[]
        strs=set(nums)

        for num in strs:
            if (num-1) not in strs:
                streak=[num]
                curr=num+1
                while curr in strs:
                    streak.append(curr)
                    curr+=1
                groups.append(streak)

        longest=0
        for g in groups:
            if(len(g)>longest):
                longest=len(g)
        return longest



        