"""
LCR 182 动态口令（原 剑指 Offer 58 - II 左旋转字符串）
https://leetcode.cn/problems/zuo-xuan-zhuan-zi-fu-chuan-lcof/
难度：Easy　专题：字符串（第 5 题）

说明：力扣中国站已把剑指 Offer 58-II 那一页改名为 LCR 182 动态口令（链接后缀没变）：
题目就是字符串左旋转 target 位，参数名改为 password / target，方法名 dynamicPassword。

题目要求：
  某公司门禁密码使用动态口令技术。初始密码为字符串 password，请返回在 target 天之后，
  密码左移 target 位后的结果。
  字符串的左旋转操作是把字符串前面的若干个字符转移到字符串的尾部。

示例：
  输入：password = "s3cur1tyC0d3", target = 4
  输出："r1tyC0d3s3cu"

  输入：password = "lrloseumgh", target = 6
  输出："umghlrlose"

  约束：1 <= target < password.length <= 10000

易错点：
  1. 字符串不可变，不能原地改；切片返回新串，且右边界**不含**（s[1:3] 只有下标 1、2）
  2. 左旋转 target 位：原串下标 0 到 target-1 的这些字符被搬到末尾
  3. 用两段切片再拼接；想清楚「哪段在前、哪段在后」，别拼成原串
  4. 切片的右边界可以省略：`s[target:]` 表示从 target 一直到末尾
  5. 进阶原地（字符数组）：整体反转 → 两段各自反转；Python 字符串不可变，口述即可
  6. 不要 for 逐个字符 `res += ch`（字符串不可变，最坏 O(n²)），用切片 O(n)

思路：
  左旋转 target 位 = 把原串切成两段，先接「下标 target 到末尾」，再接「下标 0 到 target-1」：
  `password[target:] + password[:target]`
  - `[target:]` 右边界省略：从下标 target 一直取到末尾
  - `[:target]` 左边界省略：从开头取到下标 target（不含 target）
  字符串不可变，`+` 对 str 是拼接，产生一个新字符串返回。

Complexity:
  Time: O(n)　两次切片 + 一次拼接，各扫一遍
  Space: O(n)　结果新字符串（原串不变）

Submission Log:
  2026-12-22 AC
  - 写法：`password[target:] + password[:target]`
  - 要点：切片省略边界；先放后半段、再放前半段
  - 进阶（口述）：字符数组原地 → 整体反转，再分别反转前 target 位与剩余部分
"""


class Solution(object):
    def dynamicPassword(self, password, target):
        """
        :type password: str
        :type target: int
        :rtype: str
        """
        return password[target:] + password[:target]
