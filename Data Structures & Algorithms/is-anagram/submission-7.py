class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # identify if 2 strings are annagram
        # return: true or false
        # hash map
        # check if the strings are not the same length
        # count occurences of each letter in the word
        # comapre with t

        if len(s) != len(t):
            return False

        d = {}
        for char in s:
            d[char] = 1 + d.get(char, 0)

        for char in t:
            if char in d and d[char] > 0:
                d[char] -= 1
            else:
                return False
        return True


        