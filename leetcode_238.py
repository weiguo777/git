"""
力扣 238. 除自身以外数组的乘积
Product of Array Except Self

难度: 中等  |  面试高频: 字节/阿里/腾讯/美团

题目:
    给你一个整数数组 nums，返回 answer，其中 answer[i] 等于 nums 中
    除 nums[i] 之外其余各元素的乘积。
    不允许使用除法，O(n) 时间，O(1) 额外空间（输出数组不计入）。

示例:
    输入:  [1, 2, 3, 4]
    输出:  [24, 12, 8, 6]

    输入:  [-1, 1, 0, -3, 3]
    输出:  [0, 0, 9, 0, 0]
"""

from typing import List


class Solution:
    # ============================================================
    # 方法一：前缀积 × 后缀积（标准答案，O(1) 额外空间）
    # ============================================================
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        两次遍历，不借助额外数组。

        第一遍（左→右）：answer[i] = nums[0..i-1] 的乘积
        第二遍（右→左）：answer[i] *= nums[i+1..n-1] 的乘积

        时间 O(n)，空间 O(1)
        """
        n = len(nums)
        answer = [1] * n

        # 第一遍：存前缀积
        prefix = 1
        for i in range(n):
            answer[i] = prefix          # 先赋值（此时 prefix 不含 nums[i]）
            prefix *= nums[i]           # 再乘入当前元素

        # 第二遍：乘后缀积
        suffix = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= suffix         # 乘右面积
            suffix *= nums[i]           # 更新后缀积

        return answer

    # ============================================================
    # 方法二：双数组前缀积 + 后缀积（更直观，但 O(n) 额外空间）
    # ============================================================
    def productExceptSelf_two_arrays(self, nums: List[int]) -> List[int]:
        """
        显式构建前缀积数组和后缀积数组，然后逐位相乘。

        时间 O(n)，空间 O(n)
        """
        n = len(nums)
        left = [1] * n
        right = [1] * n
        answer = [1] * n

        # 前缀积: left[i] = nums[0] * nums[1] * ... * nums[i-1]
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]

        # 后缀积: right[i] = nums[i+1] * nums[i+2] * ... * nums[n-1]
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        # 左右相乘
        for i in range(n):
            answer[i] = left[i] * right[i]

        return answer

    # ============================================================
    # 方法三：总乘积 ÷ 当前值（含除法，仅限非零场景对比理解）
    # ============================================================
    def productExceptSelf_division(self, nums: List[int]) -> List[int]:
        """
        先算总乘积，再逐位除以 nums[i]。
        含 0 时需要特判。

        时间 O(n)，空间 O(1)
        """
        n = len(nums)
        zeros = nums.count(0)

        # 两个以上 0 → 全为 0
        if zeros >= 2:
            return [0] * n

        total = 1
        for x in nums:
            if x != 0:
                total *= x

        answer = []
        for x in nums:
            if zeros == 1:
                # 恰好一个 0：只有 0 所在位置有值
                answer.append(total if x == 0 else 0)
            else:
                answer.append(total // x)

        return answer


# ================================================================
# 测试套件
# ===============
def run_tests():
    solution = Solution()

    test_cases = [
        {
            "nums": [1, 2, 3, 4],
            "expected": [24, 12, 8, 6],
        },
        {
            "nums": [-1, 1, 0, -3, 3],
            "expected": [0, 0, 9, 0, 0],
        },
        {
            "nums": [0, 0],
            "expected": [0, 0],
        },
        {
            "nums": [2, 3],
            "expected": [3, 2],
        },
        {
            "nums": [-2, -3, -5],
            "expected": [15, 10, 6],
        },
    ]

    print("=" * 60)
    print("力扣 238. 除自身以外数组的乘积 — 测试结果")
    print("=" * 60)

    for i, case in enumerate(test_cases, 1):
        nums = case["nums"]
        expected = case["expected"]

        result = solution.productExceptSelf(nums)

        passed = result == expected
        status = "[PASS]" if passed else "[FAIL]"

        print(f"\nTest {i}: {status}")
        print(f"  Input:     {nums}")
        print(f"  Output:    {result}")
        print(f"  Expected:  {expected}")
        if not passed:
            print(f"  Diff: expected {expected}, got {result}")

    print("\n" + "=" * 60)
    print("扩展测试（对比三种解法）")
    print("=" * 60)

    extra_cases = [
        [5, 6, 7, 8],
        [1, 0, 2, 0, 3],
        [10],
    ]
    methods = [
        ("前缀积×后缀积", solution.productExceptSelf),
        ("双数组法", solution.productExceptSelf_two_arrays),
        ("除法法", solution.productExceptSelf_division),
    ]

    for nums in extra_cases:
        print(f"\n输入: {nums}")
        for name, method in methods:
            try:
                print(f"  {name}: {method(nums)}")
            except Exception as e:
                print(f"  {name}: 错误 — {e}")


# ================================================================
# 逐步演示（帮助理解算法执行过程）
# ================================================================
def step_by_step():
    """打印逐步执行过程"""
    nums = [1, 2, 3, 4]
    n = len(nums)
    answer = [1] * n

    print("\n" + "=" * 60)
    print("逐步演示: nums = [1, 2, 3, 4]")
    print("=" * 60)

    # 第一遍
    print("\n【第一遍】从左到右，计算前缀积")
    prefix = 1
    for i in range(n):
        print(f"  i={i}: answer[{i}] = prefix = {prefix}, 然后 prefix = {prefix} × {nums[i]} = {prefix * nums[i]}")
        answer[i] = prefix
        prefix *= nums[i]
    print(f"  第一遍后: answer = {answer}")

    # 第二遍
    print("\n【第二遍】从右到左，乘后缀积")
    suffix = 1
    for i in range(n - 1, -1, -1):
        print(f"  i={i}: answer[{i}] = {answer[i]} × {suffix} = {answer[i] * suffix}, 然后 suffix = {suffix} × {nums[i]} = {suffix * nums[i]}")
        answer[i] *= suffix
        suffix *= nums[i]

    print(f"\n  最终: answer = {answer}")
    print(f"  验证: 2×3×4=24, 1×3×4=12, 1×2×4=8, 1×2×3=6 ✓")


if __name__ == "__main__":
    run_tests()
    step_by_step()

if __name__=="_main_":
    run_tests(
        step_by_step()
    )
    print("\n【第二遍】从右到左，乘后缀积")
    print("    目标: answer[i] *= nums[i+1] × nums[i+2] × ... × nums[n-1]")
    suffix = 1
    for i in range(n - 1, -1, -1):
        print(f"  i={i}: answer[{i}] = {answer[i]} × {suffix} = {answer[i] * suffix}, "
              f"然后 suffix = {suffix} × {nums[i]} = {suffix * nums[i]}")
        answer[i] *= suffix
        suffix *= nums[i]
if __name__=="__main__":
    run_tests()
    step_by_step()
if __name__=="__main__":
    run_tests(
        step_by_step()
    )
    print("\n[第二遍]从左到右，乘后缀积")
    print("目标：answer[i] *=nums[i+1]* nums[i+2]* ...*nums[n-1]")
    suffix =1
    for i in range(n-1,-1,-1):
        print(f"i={i}:answer[{i}]={answer[i]}")