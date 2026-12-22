class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        rack = len(nums) + 1
        list_rack = []
        for i in range(rack):
            list_rack.append([])
        
        # Counter freq
        freq = {}
        for i in nums:
            if i in freq:
                freq[i] += 1
                continue
            freq[i] = 1

        for num, req in freq.items():
            list_rack[req].append(num)
        
        ans = []
        ctr = k
        for r in range(len(list_rack)-1,0,-1):
            if list_rack[r] != []:
                for i in list_rack[r]:
                    ans.append(i)
                    ctr -= 1
                    if ctr == 0:
                        break
                if ctr == 0:
                    break
                    
        return ans
