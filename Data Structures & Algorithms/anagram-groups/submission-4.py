class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq_word = {}

        for word in strs:
            word_to_num = [0] * 26
            for e in word:
                e_num = ord(e) - 97
                word_to_num[e_num] += 1
            
            key = tuple(word_to_num)
            
            if key not in freq_word:
                freq_word[key] = [word]
            else:
                freq_word[key].append(word)
        
        ans = []
        for group in freq_word.values():
            ans.append(group)
        return ans

