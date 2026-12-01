class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        res = []

        for i in range(len(nums)):
            c = nums[i]
            count[c] = count.get(c, 0) + 1
        
        sorted_item = sorted(count.items(), key=lambda item:item[1], reverse=True)

        for item in sorted_item[:k]:
            res.append(item[0])
        return res