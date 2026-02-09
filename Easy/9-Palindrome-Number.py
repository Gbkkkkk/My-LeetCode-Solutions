import math

class Solution:
    """
    LeetCode 9. 回文数 (Palindrome Number)
    
    【学习心路历程】
    这道题让我从最基础的循环，一路杀到了 Python 底层 C 语言的性能真相。
    核心考点：字符串切片、循环控制、数位权重、性能优化。
    """

    def isPalindrome(self, x: int) -> bool:
        # --- 解法一：字符串双指针 (基础 range 版) ---
        # 核心：将数字转字符串。range(length//2) 配合索引对比首尾。
        # 这种方式最稳，逻辑最清晰。
        '''
        s = str(x)
        length = len(s)
        for i in range(length // 2):
            if s[i] != s[length - i - 1]:
                return False
        return True
        '''

        # --- 解法二：切片迭代 (进阶 enumerate 版) ---
        # 核心：使用 s[:length//2] 物理截断字符串。
        # [:] 只有两个参数，代表 [start : stop]，就像切火腿肠一样截取片段。
        # 配合 enumerate 可以同时拿到索引 i 和字符 char，代码看起来更帅。
        '''
        s = str(x)
        length = len(s)
        for i, char in enumerate(s[:length // 2]):
            if char != s[length - i - 1]:
                return False
        return True
        '''

        # --- 解法三：纯数学解法 (位运算累加 - 硬核面试版) ---
        # 1. 曾尝试“权重法”：last * (10 ** (n-i-1))
        #    结论：难绷！幂运算 (**) 成本太高。
        # 2. 优化为“左移累积法”：palnum = palnum * 10 + last
        #    优点：不转字符串，空间复杂度 O(1)。
        #    难绷点：丢掉了幂运算击败率依然只有 5% 左右。
        #    真相：Python 的 while 循环速度远慢于底层 C 实现的内置函数。
        '''
        if x < 0:
            return False
        elif x == 0:
            return True
        else:
            a = x
            palnum = 0
            while x > 0:
                last = x % 10
                x = x // 10
                palnum = palnum * 10 + last
            return palnum == a
        '''

        # --- 解法四：终极一行代码 (Pythonic 切片倒序) ---
        # [::] 有三个参数 [start : stop : step]。
        # s[::-1] 表示步长为 -1（即倒着走），实现字符串反转。
        # 性能：最快！因为底层是优化过的 C 代码，直接在内存里翻转。
        s = str(x)
        return s == s[::-1]

# --- 知识点复习 ---
# [:]  -> 两个参数：截取内容。就像切火腿。
# [::] -> 三个参数：最后一位是步长，-1 代表向后倒退走。
