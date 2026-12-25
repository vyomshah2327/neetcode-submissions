class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = dict()
        
        for cur in strs:
            tmp = [0] * 26
            for c in cur:
                tmp[97 - ord(c)] += 1

            x = tuple(tmp)
            if x in res:
                res[x].append(cur)
            else:
                res[x] = [cur]

        return list(res.values())