class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}

        for word in strs:
            sortedKey = ''.join(sorted(word))
            if sortedKey in hashMap.keys():
                hashMap[sortedKey].append(word)
            else:
                hashMap[sortedKey] = [word]

        results = list(hashMap.values())

        return results