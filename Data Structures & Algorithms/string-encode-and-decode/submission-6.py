class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedstr = ""
        for word in strs:
            length = str(len(word))
            delimiter = "#"
            encodedstr += length + delimiter + word
        return encodedstr

    def decode(self, s: str) -> List[str]:
        delimiter = "#"
        left = 0
        output = []

        while left < len(s):
            j = left
            while s[j] != delimiter:
                j += 1
            length = int(s[left:j])
            left = j + 1
            j = left + length
            output.append(s[left:j])
            left = j
        
        return output