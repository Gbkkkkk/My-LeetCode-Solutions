class Solution:
    """
    LeetCode 14. Longest Common Prefix
    
    [Dev Log]
    I explored the evolution of string processing in Python, progressing from 
    standard vertical scanning to the high-performance 'unpacking & zip' technique.
    """

    def longestCommonPrefix(self, strs: List[str]) -> str:
        # --- Approach 1: Vertical Scanning (Standard O(S) complexity) ---
        # Compare characters at the same index across all strings.
        # Note: Must handle index out-of-bounds for varying string lengths.
        """
        if not strs: return ""
        base = strs[0]
        for i in range(len(base)):
            char = base[i]
            for j in range(1, len(strs)):
                if i == len(strs[j]) or strs[j][i] != char:
                    return base[:i]
        return base
        """

        # --- Approach 2: Sorting (Lexicographical Boundary) ---
        # Sorting simplifies the problem: we only need to compare the 
        # alphabetically first and last strings.
        """
        if not strs: return ""
        strs.sort()
        first, last = strs[0], strs[-1]
        count = 0
        for i in range(min(len(first), len(last))):
            if first[i] != last[i]: break
            count += 1
        return first[:count]
        """

        # --- Approach 3: Pythonic Unpacking & Zip (Optimal Readability) ---
        # Utilizing Python's functional features to process strings column-wise.
        
        # 1. zip(*strs): Unpacks the list and aligns strings vertically by index.
        # 2. set(columns): Removes duplicates. If length is 1, characters are identical.
        
        res = ""
        # Zip automatically stops at the shortest string, preventing IndexErrors.
        for columns in zip(*strs):
            if len(set(columns)) == 1:
                res += columns[0]
            else:
                break
        return res

# --- Key Takeaways for Transferred Credits ---
# - Iterable Unpacking (*): Efficiently passing multiple arguments.
# - Zip & Set: Mastering Python's built-in data structures for O(N) lookup.
# - Edge Case Management: Handling empty lists and single-element inputs.





class Solution:
    """
    LeetCode 14. 最长公共前缀 (Longest Common Prefix)
    
    【学习笔记】
    这道题我经历了三个阶段的进化：纵向扫描 -> 排序对比 -> 矩阵解包 (zip)。
    """

    def longestCommonPrefix(self, strs: List[str]) -> str:
        # --- 方案一：纵向扫描 (Vertical Scanning) ---
        # 逻辑：以第一个词为基准，每一列每一列地对比。
        # 核心：i == len(strs[j]) 检查是为了防止索引越界。
        # 难绷：最后一定要 return 原字符串，确保 ["a"] 这种单元素数组通过。
        '''
        if not strs: return ""
        base = strs[0]
        for i in range(len(base)):
            char = base[i]
            for j in range(1, len(strs)):
                if i == len(strs[j]) or strs[j][i] != char:
                    return base[:i]
        return base
        '''

        # --- 方案二：排序对比首尾 (Sort & Compare) ---
        # 逻辑：对字符串数组进行排序后，公共前缀一定只取决于“字典序”最小和最大的两个词。
        # 技巧：strs.sort() 后只需对比 strs[0] 和 strs[-1]。
        # 反思：维护 count 变量做切片虽然优雅，但在测试集很小时，内存优势并不明显。
        '''
        if not strs: return ""
        strs.sort()
        first, last = strs[0], strs[-1]
        count = 0
        for i in range(min(len(first), len(last))):
            if first[i] != last[i]:
                break
            count += 1
        return first[:count]
        '''

        # --- 方案三：矩阵解包 (Pythonic Zip + Set) ---
        # 这是我发现的最聪明的解法，利用了 Python 的三个神技：
        
        # 1. 解包 (*strs)：把列表拆开，strs = ["abc", "abd"] 变成 "abc", "abd"。
        # 2. 拉链 (zip)：把所有单词按位对齐。第一轮拿所有单词的第0位，第二轮拿第1位...
        # 3. 集合 (set)：利用去重特性。如果一列字符 set 后的长度为 1，说明全员一致。
        
        res = ""
        # zip 会自动以最短的单词为准停止，天然避开了索引越界问题
        for columns in zip(*strs):
            if len(set(columns)) == 1:
                res += columns[0]
            else:
                break
        return res

# --- 语法精要 ---
# 1. *strs (Unpacking): 
#    就像把书架上的书全抽出来整齐摆在桌面上。
# 2. zip(*strs):
#    纵向打包。第一轮循环拿到的是所有单词的第 0 个字母组成的元组。
# 3. set(columns):
#    快速去重。set(('f', 'f', 'f')) -> {'f'}，长度为 1 说明匹配。

# --- 性能笔记 ---
# 方案三利用了 Python 内置的底层 C 实现，虽然内存消耗略大（因为创建了元组），
# 但在处理中等规模数据时，代码的可读性和执行效率非常平衡。
