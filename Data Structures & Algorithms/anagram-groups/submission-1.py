class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Brute:
            # Create a dict; 
            # Make the key the sorted string, 
            # Make the val an array containing unsorted strings
            # Return list of all vals
        myDict = {}
        ret_array = []
        for word in strs:
            sorted_word = ''.join(sorted(word))
            if sorted_word not in myDict:
                myDict[sorted_word] = []
                myDict[sorted_word].append(word)
            else:
                myDict[sorted_word].append(word)
        for key in myDict:
            ret_array.append(myDict[key])
        return ret_array

