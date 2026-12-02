1. valid_anagrams

2. 3_Sum
    -> i + j + k should be zero. The point is
    j + k = -i, For this to happen j, k should be unique numbers 
    so in a sorted list, these unique combinations are adjacent to each other.
    And now every time we find a match we can confidently change both j and k while they are not similar. 

    Same goes for i, every time we increment i, check if its not equal to the previous one. 