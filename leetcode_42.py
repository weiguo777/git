"""42. 接雨水
Trapping Rain Water

难度: 困难  |  面试高频: 字节/阿里/腾讯/美团/Google

题目:
    给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，
    计算按此排列的柱子，下雨之后能接多少雨水。

示例:
    输入:  [0,1,0,2,1,0,1,3,2,1,2,1]
    输出:  6
    图示: 上面数组能接 6 个单位的雨水

    输入:  [4,2,0,3,2,5]
    输出:  9
"""

from typing import List


class Solution:
    # ============================================================
    # 方法一：双指针（最优解，O(n) 时间，O(1) 空间）
    # ============================================================
    def trap(self, height: List[int]) -> int:
        """
        核心思想：
            每个位置 i 能接的水 = min(左边最高, 右边最高) - height[i]

        双指针技巧：
            left=0, right=n-1 相向而行。
            维护 left_max（左边已扫描过的最大值）和 right_max（右边已扫描过的最大值）。

            对于 left 指针：left_max 确定（左边都扫过了），
                         right_max 虽不确定，但只需要「另一边至少有这么高」。
            如果 height[left] < height[right]，则 left 处水量由 left_max 决定；
            否则 right 处水量由 right_max 决定。

        时间 O(n)，空间 O(1)
        """
        n = len(height)
        if n == 0:
            return 0

        left, right = 0, n - 1
        left_max = right_max = 0
        water = 0

        while left < right:
            if height[left] < height[right]:
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    water += left_max - height[left]
                left += 1
            else:
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    water += right_max - height[right]
                right -= 1

        return water

    # ============================================================
    # 方法二：动态规划（前缀/后缀最大值，O(n) 时间，O(n) 空间）
    # ============================================================
    def trap_dp(self, height: List[int]) -> int:
        """
        最直观的思路：
            1. left_max[i]  = max(height[0..i])     —— 从左往右
            2. right_max[i] = max(height[i..n-1])   —— 从右往左
            3. water += min(left_max[i], right_max[i]) - height[i]

        时间 O(n)，空间 O(n)
        """
        n = len(height)
        if n == 0:
            return 0

        left_max = [0] * n
        left_max[0] = height[0]
        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], height[i])

        right_max = [0] * n
        right_max[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], height[i])

        water = 0
        for i in range(n):
            water += min(left_max[i], right_max[i]) - height[i]

        return water

    # ============================================================
    # 方法三：单调递减栈（O(n) 时间，O(n) 空间）
    # ============================================================
    def trap_stack(self, height: List[int]) -> int:
        """
        用单调栈模拟"洼地"的形成：

        遍历每个柱子 h = height[i]：
        - 当栈非空且 h > height[栈顶] 时，形成洼地：
            栈顶 = 洼地底部（弹出）
            新栈顶 = 左边界
            水量 = (min(左边界, h) - 底部) × (i - 左边界 - 1)
        - 当前索引入栈（保持栈内高度递减）

        时间 O(n)，空间 O(n)
        """
        stack = []      # 存下标，对应高度严格递减
        water = 0

        for i, h in enumerate(height):
            while stack and h > height[stack[-1]]:
                bottom = stack.pop()
                if not stack:
                    break
                left = stack[-1]
                width = i - left - 1
                depth = min(height[left], h) - height[bottom]
                water += width * depth
            stack.append(i)

        return water


# ================================================================
# 测试套件
# ================================================================
def run_tests():
    solution = Solution()

    test_cases = [
        {"height": [0,1,0,2,1,0,1,3,2,1,2,1], "expected": 6},
        {"height": [4,2,0,3,2,5],               "expected": 9},
        {"height": [],                           "expected": 0},
        {"height": [1],                          "expected": 0},
        {"height": [2,1,2],                      "expected": 1},
        {"height": [5,4,3,2,1],                  "expected": 0},   # 单调递减
        {"height": [1,2,3,4,5],                  "expected": 0},   # 单调递增
        {"height": [3,0,0,2,0,4],                "expected": 10},
    ]

    methods = [
        ("双指针", solution.trap),
        ("动态规划", solution.trap_dp),
        ("单调栈", solution.trap_stack),
    ]

    print("=" * 60)
    print("力扣 42. 接雨水 — 测试结果")
    print("=" * 60)

    for i, case in enumerate(test_cases, 1):
        height = case["height"]
        expected = case["expected"]

        print(f"\nTest {i}: height = {height}")
        print(f"  Expected: {expected}")

        for name, method in methods:
            result = method(height[:])
            status = "PASS" if result == expected else "FAIL"
            print(f"  {name:8s}: {result}  [{status}]")


# ================================================================
# 逐步演示（双指针）
# ================================================================
def step_by_step():
    height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    n = len(height)

    print("\n" + "=" * 60)
    print(f"双指针逐步演示: height = {height}")
    print("=" * 60)

    left, right = 0, n - 1
    left_max = right_max = 0
    water = 0
    step = 0

    while left < right:
        step += 1
        hl, hr = height[left], height[right]
        print(f"\nStep {step}: left={left}(h={hl}), right={right}(h={hr}), "
              f"left_max={left_max}, right_max={right_max}, water={water}")

        if hl < hr:
            if hl >= left_max:
                left_max = hl
                print(f"  -> 更新 left_max = {left_max}")
            else:
                add = left_max - hl
                water += add
                print(f"  -> 位置 {left} 接水 {add}")
            left += 1
        else:
            if hr >= right_max:
                right_max = hr
                print(f"  -> 更新 right_max = {right_max}")
            else:
                add = right_max - hr
                water += add
                print(f"  -> 位置 {right} 接水 {add}")
            right -= 1

    print(f"\n总接水量: {water} OK")


# ================================================================
# ASCII 可视化
# ================================================================
def visualize():
    height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    n = len(height)
    max_h = max(height)

    # 计算每个位置水深
    lm = [0] * n
    lm[0] = height[0]
    for i in range(1, n):
        lm[i] = max(lm[i - 1], height[i])

    rm = [0] * n
    rm[n - 1] = height[n - 1]
    for i in range(n - 2, -1, -1):
        rm[i] = max(rm[i + 1], height[i])

    water = [min(lm[i], rm[i]) - height[i] for i in range(n)]

    print("\n" + "=" * 60)
    print(f"降雨示意图 (总计 {sum(water)} 单位雨水)")
    print("=" * 60)

    for level in range(max_h, -1, -1):
        line = ""
        for i in range(n):
            if height[i] > level:
                line += "█"
            elif height[i] + water[i] > level:
                line += "~"
            else:
                line += " "
        print(f"  {line}")

    print("  " + "".join(str(h) for h in height))
    print()


if __name__ == "__main__":
    run_tests()
    step_by_step()
    visualize()
