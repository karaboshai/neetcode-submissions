class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for i in range(len(strs)):
            encoded_str += str(len(strs[i]))+"#"+strs[i] 
        return encoded_str

    def decode(self, s: str) -> List[str]:
        done = False
        results = []

        count = 0
        while not done:
            if s and s[0].isdigit():
                sep = s.index("#")          # first '#' marks the end of the length
                count = int(s[:sep])        # the length can have several digits
                start = sep + 1             # the word begins right after '#'

                str_word = s[start:start + count]
                results.append(str_word)
                s = s[start + count:]       # drop the part we've consumed
            else:
                done = True

        return results


        
