1. valid_anagrams

2. 3_Sum
    -> i + j + k should be zero. The point is
    j + k = -i, For this to happen j, k should be unique numbers 
    so in a sorted list, these unique combinations are adjacent to each other.
    And now every time we find a match we can confidently change both j and k while they are not similar. 

    Same goes for i, every time we increment i, check if its not equal to the previous one. 


3. Container with Most Water

4. Trapping Running Water ( precomputation + traversal in the opposite direction. )
    -> The trick was to find max_left and max_right for every index, the max right was easy as you are starting from right and get to compare every current idx with the max_right
    -> The max_left intuition should have been arrived with this logic. You can start from the last and compute max_left for every indices in the list, this is precomputation of left indexes. 
    -> Prior to these I had an O(n^2) sol which looked for max_left every traversal. If max_left, found it assigned the max_left index value to every elem in the range current_idx to max_left and kept max_left as None. This logic has a run for his life every time the heights are in the Descending order. 
    -> I feel maybe every two pointers problem should start from either end. 

    