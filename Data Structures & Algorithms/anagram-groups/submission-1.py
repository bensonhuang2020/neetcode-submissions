class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # simply put, we just create a dictionary, sort each str to use as key, append the list. yay.
        anagrams = {}
        res = []
        for string in strs:
            sorted_str = "".join(sorted(string))
            if sorted_str not in anagrams:
                anagrams[sorted_str] = []
            anagrams[sorted_str].append(string)

        for anagram in anagrams:
            res.append(anagrams[anagram])
        return res