class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        bucket = [[] for _ in range(len(nums) + 1)]

        for n, f in freq.items():
            bucket[f].append(n)
        
        res = []
        for freq in range(len(bucket) - 1, -1, -1):
            for num in bucket[freq]:
                res.append(num)
                if len(res) == k:
                    return res
        