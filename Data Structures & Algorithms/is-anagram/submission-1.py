# LEBOWITZ
# Listen
# Example
# Brute Force
# Optimize
# Work through
# Implement
# Test
# Z-done


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Brute force
            # sort(s)
            # sort(t)
            # return sorted_s = sorted_t
        # Optimize
            # This is pretty good
        return sorted(s) == sorted(t)