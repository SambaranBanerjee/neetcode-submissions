class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_Len = 0
        max_Freq = 0
        count = {}
        left = 0
        for right, char in enumerate(s):
            count[char] = count.get(char, 0) + 1
            max_Freq = max(max_Freq, count[char])
            
            if (right - left + 1) - max_Freq > k:
                count[s[left]] -= 1
                left += 1
            
            max_Len = max(max_Len, right - left + 1)

        return max_Len
                     
