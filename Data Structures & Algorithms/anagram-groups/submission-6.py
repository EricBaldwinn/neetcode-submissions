class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        for word in strs:
            order = [0] * 26
            for char in word:
                index = ord(char) - ord("a")
                order[index] += 1
            
            key = tuple(order)
            group[key].append(word)
        
        return list(group.values())

        