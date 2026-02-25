class Solution:
    """
    LeetCode 20. Valid Parentheses
    
    [Dev Log]
    Implemented an optimal O(n) solution using a Stack (LIFO) and a Hash Map. 
    This problem highlights the importance of auxiliary data structures in 
    maintaining linear order and verifying symmetry.
    """

    def isValid(self, s: str) -> bool:
        # Pre-check: A valid string must have an even length.
        # This optimization handles odd-length edge cases instantly.
        if len(s) % 2 != 0:
            return False

        # Stack to store open brackets in a Last-In, First-Out manner.
        stack = []
        # Mapping closing brackets to their corresponding opening pairs.
        # Dictionary keys are the characters we encounter during validation.
        match = {')': '(', '}': '{', ']': '['}

        for char in s:
            # If it's an opening bracket, push it onto the stack.
            if char in "({[":
                stack.append(char)
            # If it's a closing bracket, validate against the top of the stack.
            elif char in match:
                # 1. Check for underflow (closing bracket with no opener).
                # 2. Check for mismatch using the dictionary.
                if not stack or stack[-1] != match[char]:
                    return False
                # pop() removes the element and confirms the match.
                stack.pop()
        
        # Final validation: Stack must be empty if all pairs matched.
        return len(stack) == 0

# Complexity Analysis:
# - Time Complexity: O(n), where n is the length of string s.
# - Space Complexity: O(n) in the worst case (e.g., all opening brackets).

# --- Key Takeaways for UMich ---
# - Stack Implementation: Leveraging list as a stack for LIFO operations.
# - Dictionary Lookup: Efficient O(1) pair matching.

核心逻辑：利用栈 (Stack) 后进先出的特性处理对称匹配。遇到左括号就“入栈”，遇到右括号就拿栈顶元素来“消消乐”。

数据结构分工：

[] (列表作栈)：记录等待匹配的左括号序列。

{} (字典)：存储匹配关系。注意：字典的 key 是右括号（待检验项），value 是对应的左括号（匹配目标）。

语法细节：

.pop()：这个函数非常霸道，它在删除栈顶元素的同时，还会把这个值返回给你（虽然本题只用了它的删除功能）。

奇数判定：len(s) % 2 != 0 是个神来之笔，括号成对出现，总数一定是偶数，不是偶数直接判死刑。

难绷点：

一定要先检查 if not stack，否则如果第一个字符就是右括号（如 ")"），直接访问 stack[-1] 会导致程序崩溃。





# - Edge Case Handling: Using parity check (length % 2) for early termination.
