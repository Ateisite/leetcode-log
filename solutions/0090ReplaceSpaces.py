"""
LCR 122 路径加密（原 剑指 Offer 05 替换空格，力扣同页改版）
https://leetcode.cn/problems/ti-huan-kong-ge-lcof/
难度：Easy　专题：字符串（第 3 题）

说明：力扣中国站已把剑指 Offer 05 那一页改名为 LCR 122（链接后缀没变），题目从
「空格 → "%20"」变成了「"." → 空格 " "」，方法名也变成 pathEncryption(self, path)。
考点完全一样：字符串不可变 → 遍历字符 + 新容器收集 + join 回字符串。

题目要求：
  假定一段路径记作字符串 path，其中以 "." 作为分隔符。
  现需将路径加密，加密方法为将 path 中的分隔符替换为空格 " "，请返回加密后的字符串。

示例：
  输入：path = "a.aef.qerf.bb"
  输出："a aef qerf bb"

  约束：0 <= path.length <= 10000

易错点：
  1. 字符串不可变，不能写 path[i] = " "
  2. 判的是句点 "."，追加的是空格 " "（和原版 空格→"%20" 正好反过来）
  3. `path.replace(".", " ")` 一行能过，但本题是练习手动扫描，先自己写
  4. 直接 `for ch in path` 拿字符即可，不需要下标
  5. 最后要 `return` 拼接结果，别漏

思路：
  字符串不可变，不能原地改 path[i]，所以借助可变容器收集：
  1. 新建列表 res（append 是 O(1)，不搬字符串内容）
  2. for ch in path 逐个字符扫描：是 "." 就 append 空格 " "，否则原样 append ch
  3. ''.join(res) 一次性拼回新字符串返回
  一句话版：path.replace(".", " ") 也能过，本题是练手写扫描。

Complexity:
  Time: O(n)　扫描一遍 + join 拼一遍
  Space: O(n)　res 列表与结果新字符串

Submission Log:
  2026-12-22 自己重做（12-20 版由 Claude 代写；本次未参照旧版独立完成，力扣 AC）
  - 初稿缺 else：`if st == " ": res.append("%20")` 后 `res.append(st)` 每轮都执行，
    空格字符会多拼一份（本地 "We are happy." → "We%20 are%20 happy."）
  - 改法：第二句收进 `else:`
  - 力扣页面已改为 LCR 122 路径加密（"." → " "），方法同步改 pathEncryption(self, path)，
    本地 6 组用例（含 "a.aef.qerf.bb"、""、"..."、"a."、".a"）全过后 AC
"""


class Solution(object):
    def pathEncryption(self, path):
        """
        :type path: str
        :rtype: str
        """
        res = []
        for st in path:
            if st == ".":
                res.append(" ")
            else:
                res.append(st)
        return ''.join(res)
