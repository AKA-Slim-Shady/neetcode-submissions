class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        opening = {'{', '[', '('}

        for i in s:
            if i in opening:
                st.append(i)
            else:
                if not st:
                    return False
                last = st.pop()
                if not ((i == ']' and last == '[') or 
                        (i == '}' and last == '{') or 
                        (i == ')' and last == '(')):
                    return False

        return not st
