class Solution:
    """
    LeetCode 1. 两数之和 (Two Sum)
    
    【学习笔记】
    这是我算法进阶的分水岭。我理解了为什么“循环套循环”是性能杀手，
    并学会了利用 Python 字典（哈希表）实现瞬间查表。
    """

    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # --- 方案一：暴力搜索 (Double For-Loop) ---
        # 逻辑：两层循环，挨个尝试所有组合。
        # 缺点：时间复杂度 O(n^2)。如果数组有 1 万个数，要计算 1 亿次，慢得难绷。
        '''
        for i, num1 in enumerate(nums):
            for j, num2 in enumerate(nums):
                if i < j: # 避免重复计算同一对，且不能自己加自己
                    if num1 + num2 == target:
                        return [i, j]
        '''

        # --- 方案二：哈希表/字典优化 (One-Pass Hash Table) ---
        # 逻辑：与其漫无目的地寻找 num2，不如在走的过程中把看过的数存进“查号本”。
        # 核心：利用字典 (Dictionary) 存储 {数值: 索引}。
        # 优势：时间复杂度 O(n)。查字典的速度是常数级的，几乎瞬间完成。
        
        # 1. 创建一个空字典，作为我们的“查号本”
        dic = {} # 操作：dic[key] = value
        
        # 2. 遍历数组，同时记录索引 i 和当前值 num1
        for i, num1 in enumerate(nums):
            # 3. 计算我们需要的那个“另一半”是多少
            num2 = target - num1
            
            # 4. 检查“另一半”是否已经在我们的查号本里了
            # 这里使用了 `if num2 in dic`，这是字典的高效查找操作
            if num2 in dic:
                # 如果在，直接返回 [之前那个数的索引, 当前索引]
                return [dic[num2], i]
            
            # 5. 如果不在，把当前的数存入查号本，方便后面的人来找它
            # 注意：存入的是 {数字: 索引}
            dic[num1] = i
        
        return []

# --- 字典 (Dictionary) 核心操作复习 ---
# - 创建：hashtable = {}
# - 存入/更新：hashtable[2] = 0  (存入数字2，其索引为0)
# - 查找 key：if 7 in hashtable (判断 7 是否作为 key 存在)
# - 读取 value：idx = hashtable[7] (获取 7 对应的索引值)

# --- 总结反思 ---
# 1. 不要写循环套循环：对于查找类问题，字典是降维打击。
# 2. 差值思维：target - num1 这种转化，把“寻找两个数”变成了“寻找一个特定数”。
