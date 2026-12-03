class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1
        while left < right:
            if numbers[left] + numbers[right] < target: 
                left += 1

            elif numbers[left] + numbers[right] > target:
                right -= 1

            else:
                break

        return [left + 1, right + 1]

def main():
    sol = Solution()
    sol.twoSum([2,7,11,15], 9)

if __name__ == '__main__':
    main()