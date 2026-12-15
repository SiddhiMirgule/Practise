# https://leetcode.com/problems/reverse-string/description/?utm_source=chatgpt.com
str1 = ["h","e","l","l","o"]
for i in range(0,len(str1)):
    s1 =str1[::-1]
print(s1)

#modify s in place
#s[:] = s[::-1]