class Solution:
    def isValid(self, s: str) -> bool:
        temp = ['Not Equal']

        mappings = { ")":"(", "]": "[", "}":"{"}

        for _str in s:
            if _str in ['(','[', '{']:
                temp.append(_str)

            elif mappings[_str] == temp[-1]:
                temp.pop()

            else:
                return False

        if len(temp) == 1:
            return True

        return False

    
def main():
    sol = Solution()
    sol.isValid("()")

if __name__ == '__main__':
    main()