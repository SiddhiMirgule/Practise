# https://leetcode.com/problems/goal-parser-interpretation/description/?utm_source=chatgpt.com

string = "G()()()()(al)"
str = string.replace("G","G").replace("()","o").replace("(al)","al")
print(str)