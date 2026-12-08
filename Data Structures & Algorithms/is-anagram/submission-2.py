class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # using the counter library, we can check if the counts of all characters in each string match up

        # sChars = {}
        # tChars = {}

        # for c in s:

        # Time complexity: O(n + m), where n is length of s and m is length of t
        # Space Complexity: O(1) since its bounded by english alphabetof 26 characters?

        return Counter(s) == Counter(t)