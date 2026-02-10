class Solution:
    """
    LeetCode 13. 罗马数字转整数 (Roman to Integer)
    
    【学习笔记】
    这道题的核心矛盾在于：罗马数字通常是从大到小排列，但存在“左减”的情况（如 IV = 4）。
    我探索了三种逻辑进化方向：
    """

    def romanToInt(self, s: str) -> int:
        # --- 方案一：正向遍历 + 未来检查 ---
        # 逻辑：每次和 s[i+1] 比较，如果当前比后一个小，说明是特殊减法。
        # 缺点：i+1 容易溢出，最后一位需要手动补齐，且多次查表 (val[s[i+1]]) 影响效率。
        '''
        res = 0
        val = {'M': 1000,'D':500,'C':100,'L':50,'X':10,'V':5,'I':1}
        for i in range(len(s) - 1):
            if val[s[i]] >= val[s[i + 1]]:
                res += val[s[i]]
            else:
                res -= val[s[i]]
        res += val[s[-1]] # 补齐最后一位
        return res
        '''

        # --- 方案二：反向遍历 (与过去比较) ---
        # 逻辑：从右往左走，用 prev_value 记住“上一个（其实是右边的）”值。
        # 优点：消除了 i+1 溢出的风险，且每次循环只查一次字典，减少了计算量。
        # 难绷：虽然逻辑更优，但在 LeetCode 某些测试集下由于 Python 解释器波动，分数可能反而变低。
        '''
        val = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = prev_value = 0
        for char in reversed(s):
            current_value = val[char]
            if current_value < prev_value:
                total -= current_value # 遇到左减情况
            else:
                total += current_value
            prev_value = current_value
        return total
        '''

        # --- 方案三：暴力替换法 (极致简洁) ---
        # 逻辑：利用 replace 把特殊情况 (IV, IX 等) 直接展开为纯加法形式 (IIII, VIIII)。
        # 优点：代码极其直观，利用 Python 内置的 sum 和生成器表达式。
        # 思考：这体现了“空间/预处理换取逻辑简单”的思路。
        
        s = s.replace("IV", "IIII").replace("IX", "VIIII")
        s = s.replace("XL", "XXXX").replace("XC", "LXXXX")
        s = s.replace("CD", "CCCC").replace("CM", "DCCCC")
        
        val = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}
        
        # 使用生成器表达式进行求和
        return sum(val[char] for char in s)

# --- 知识点总结 ---
# 1. 字典 (Dict) 查表：相比 if-elif 分支，查表法代码更整洁。
# 2. reversed()：反向遍历在处理“左侧依赖”问题时有奇效。
# 3. str.replace()：有时候把复杂逻辑化简为字符串预处理，性能不一定最强，但可读性无敌。

# 难绷反思：
# 同样的逻辑，Python 的分数就像心电图。重点在于理解 O(n) 的时间复杂度，
# 不要过度纠结于几毫秒的服务器波动。
