class Solution:
    def longestCommonPrefix(self, words: list[str]) -> str:
        min_length = min(len(w) for w in words)
        # ch = words[0][1]
        # print(ch)
        prefix = []
        
        for i in range(min_length):
            ch = words[0][i]
            if all(w[i] == ch for w in words[1:]):
                prefix.append(ch)
            else:
                break
        
        return "".join(prefix)
