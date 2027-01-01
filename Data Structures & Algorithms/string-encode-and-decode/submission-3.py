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
                sep = s.index("#")          
                count = int(s[:sep])        
                start = sep + 1  

                str_word = s[start:start + count]
                results.append(str_word)
                s = s[start + count:] 
            else:
                done = True

        return results


        
