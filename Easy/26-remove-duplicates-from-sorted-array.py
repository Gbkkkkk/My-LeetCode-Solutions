class Solution:
    """
    LeetCode 26. Remove Duplicates from Sorted Array
    
    [Dev Log]
    Optimized the solution from O(n^2) using pop() to O(n) using the Two-Pointer 
    technique. This approach efficiently handles in-place array modification, 
    matching the logic used in conditional probability and stochastic modeling 
    where we transition states only when a specific condition is met.
    """

    def removeDuplicates(self, nums: List[int]) -> int:
        # Edge case: If the array is empty, return 0 unique elements.
        if not nums:
            return 0

        # 'k' acts as the slow pointer, tracking the position for the next unique element.
        # We start k at 1 because the first element is always unique by default.
        k = 1
        
        # 'j' is the fast pointer, scanning through the array to find new values.
        for j in range(1, len(nums)):
            # If current element is different from the previous one, it's a new unique value.
            if nums[j] != nums[j - 1]:
                # Move the unique value to the 'k-th' position.
                nums[k] = nums[j]
                # Increment k to prepare for the next discovery.
                k += 1
                
        # Return k, which represents the count of unique elements found.
        return k

# Complexity Analysis:
# - Time Complexity: O(n), where n is the length of nums. We scan the array once.
# - Space Complexity: O(1), as we modify the array in-place without extra space.

# --- Key Takeaways for Transferred Credits ---
# - Two-Pointer Technique: Efficiently managing indices for in-place updates.
# - In-place Modification: Avoiding expensive O(n) operations like pop() or slice re-assignment.
# - Statistical Parallel: Similar to state transitions in discrete probability chains.
