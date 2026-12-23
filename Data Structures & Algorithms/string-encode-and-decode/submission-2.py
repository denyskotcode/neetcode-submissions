from typing import List
from collections import defaultdict

class Solution:

    def encode(self, strs: List[str]) -> str:
        final = ""
        for word in strs:
            final += str(len(word)) + "#" + str(word)
        return final

    def decode(self, s: str) -> List[str]:
        final = []
        i = 0
        while(i < len(s)):
            j = i
            while(s[j] != "#"):
                j += 1
            length = int(s[i:j])
            word_start = j + 1
            word_end = word_start + length
            final.append(s[word_start:word_end])
            i = word_end
        return final

