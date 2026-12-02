class Solution:
    def maxArea(self, height: list[int]) -> int:
        i, j = 0, len(height) - 1

        max_area = 0
        highest_left_wall = height[i]
        highest_right_wall = height[j]

        while i < j:

            area = min(height[i], height[j]) * (j - i)
            max_area = max(area, max_area)
            highest_right_wall = max(height[j], highest_right_wall)
            highest_left_wall = max(height[i], highest_left_wall)

            if height[i] >= height[j]:
                j -= 1

                while i < j and height[j] < highest_right_wall:
                    j -= 1

            elif height[i] < height[j]:
                i += 1

                while  i < j and height[i] < highest_left_wall:
                    i += 1

        return max_area

def main():
    sol = Solution()
    print(sol.maxArea([4, 3, 2, 1, 4]))


if __name__ == '__main__':
    main()




# -> if j is smaller, keep decrementing j till you greater than j