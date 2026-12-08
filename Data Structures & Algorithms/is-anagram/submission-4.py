class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        needed = [0] * 26

        for char in s:
            index = ord(char) - ord("a")
            needed[index] += 1
        
        given = [0] * 26

        for char in t:
            index = ord(char) - ord("a")
            given[index] += 1
        
        return given == needed
        