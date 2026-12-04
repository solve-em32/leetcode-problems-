class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        res = []
        n = len(nums)

        for i in range(n - 2):
            # If the smallest possible sum from index i is > 0, no further triplets can sum to 0
            if nums[i] > 0:
                break

            # Skip duplicate values for the fixed element
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, n - 1
            target = -nums[i]

            while left < right:
                curr_sum = nums[left] + nums[right]

                if curr_sum == target:
                    res.append([nums[i], nums[left], nums[right]])

                    # Skip duplicates on both ends
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    left += 1
                    right -= 1
                elif curr_sum < target:
                    left += 1
                else:
                    right -= 1

        return res