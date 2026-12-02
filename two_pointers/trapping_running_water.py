from typing import Optional

class Solution:
    def trap(self, height: list[int]) -> int:
        max_left = 0
        self.height = height

        units_of_water = 0 

        max_left, max_right = 0, 1
        max_righties: list = self._get_max_rights()
        for current_idx in range(1, len(height)):
            if height[max_left] <= height[current_idx]:
                max_left = current_idx
                continue
                
            max_right = max_righties[current_idx]

            if max_right is not None:  
                units_of_water += min(height[max_left], max_right) -  height[current_idx]
            else:
                max_right = current_idx

        return units_of_water

    def _get_max_rights(self) -> list:
        max_righties = []
        temp_max = 0
        i = len(self.height) - 1
        while i >= 0:
            if self.height[i] > temp_max:
                temp_max = self.height[i]

            if self.height[i] == temp_max: 
                max_righties.append(None)

            else:
                max_righties.append(temp_max)

            i -= 1

        max_righties.reverse()
        return max_righties


def main():
    sol = Solution()
    sol.trap([3, 2, 1, 3])


if __name__ == '__main__':
    main()