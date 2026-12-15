class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq:list[int,int]={}
        for num in nums:
            freq[num]=freq.get(num,0)+1

        ranked=sorted(freq.keys(),key=lambda x:freq[x],reverse=True)
        return ranked[:k]
        