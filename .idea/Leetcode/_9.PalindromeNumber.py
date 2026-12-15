# https://leetcode.com/problems/palindrome-number/?utm_source=chatgpt.com
def main():
    x = input("number? : ")
    print(palindrome(x))

def palindrome(x):
    y = x[::-1]

    if x == y:
        return True
    else:
        return False
main()
