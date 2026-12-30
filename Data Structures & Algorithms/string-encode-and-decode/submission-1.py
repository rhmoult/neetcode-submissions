#LEBOWITZ

class Solution:

    def encode(self, strs: List[str]) -> str:
        #Brute:
        # len1, hash1, string1, len2, hash2, string2, etc
        output = ''
        for string in strs:
            output += str(len(string)) + '#' + string
        return output

    def decode(self, s: str) -> List[str]:
        s = list(s)
        output = []
        index = 0
        while s:
            length_str = ''
            while s[index] != '#':
                length_str += s.pop(0)
            if s[index] == '#':
                s.pop(0)
                output.append(''.join((s[:int(length_str)])))
                for i in range(0,int(length_str)):
                    s.pop(0)
        return output