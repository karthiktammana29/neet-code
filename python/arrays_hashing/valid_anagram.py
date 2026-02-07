#Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.An anagram is a string that contains the exact same characters as another string, but the order of the characters can be different.
#It's an anagram if teh character occurs the same number of times, since there should be only 1 occurrence. Hence sort it and check for it's equality


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)