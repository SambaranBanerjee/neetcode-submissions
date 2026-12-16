class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)

        sorted_items = sorted(count.items(), key = lambda item: item[1], reverse=True)

        output = []
        for i in range(k):
            output.append(sorted_items[i][0])

        return output