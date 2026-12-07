class Solution:

    def threeSum(self, nums: list[int]) -> list[list[int]]:

        nums = sorted(nums)

        i = 0

        result_list = []

        while i < len(nums) - 1:

            target_val = -nums[i]
            j, k = i + 1, len(nums)

            while j < k:

                if nums[j] + nums[k] == target_val:
                    result_list.append([nums[i], nums[j], nums[k]])

                    j += 1
                    k -= 1

                    while j < k and nums[j] == nums[j - 1]:
                        j += 1

                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1

                elif nums[j] + nums[k] > target_val:
                    k -= 1

                elif nums[j] + nums[k] < target_val:
                    j += 1

            i += 1
            while i < len(nums) - 1 and nums[i] == nums[i - 1]:
                i += 1

        return result_list

def main():
    print(Solution().threeSum([0, 0, 0, 0]))

if __name__ == "__main__":
    main()