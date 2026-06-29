# 1456. Maximum Number of Vowels in a Substring of Given Length

# Pseudocode
    # 1. Define vowels as a set: {'a', 'e', 'i', 'o', 'u'}
    # 2. count vowels in the first window (first k characters)
    # 3. set max_vowels = that count
    # 4. slide the window from position k to the end of string:
        # - if the new character coming IN is a vowel, count += 1
        # - if the character going OUT (i - k) is a vowel, count -= 1
        # - update max_vowels if count is bigger
    # 5. return max_vowels

class Solution(object):
    def maxVowels(self, s, k):
        
        vowels = {'a', 'e', 'i', 'o', 'u'}
        count = 0

        for char in s[:k]:
            if char in vowels:
                count += 1
        max_count = count

        for i in range(k, len(s)):
            if s[i] in vowels:
                count += 1
            if s[i -k] in vowels:
                count -= 1
            max_count = max(max_count, count)
        return max_count 
