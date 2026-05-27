class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}

        for x in nums:
            if x in hashMap.keys():
                hashMap[x] = hashMap[x] + 1
            else:
                hashMap[x] = 1

        # For future this one line below does everything seen above
        #hashMap = Counter(nums) Note you need to import this from collections

        # Create an empty list for each possible frequency
        buckets = [[] for _ in range(len(nums) + 1)]
        for number, frequency in hashMap.items():
            buckets[frequency].append(number)

        results = []
        length = len(buckets)
        
        for i in range(len(buckets) - 1, -1, -1):
            if buckets[i]:
                results.extend(buckets[i])

            if len(results) >= k:
                return results[:k]


        return results[:k]