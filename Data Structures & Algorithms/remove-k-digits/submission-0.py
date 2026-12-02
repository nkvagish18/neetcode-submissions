class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        st = []
        for digit in num:
            while st and k > 0 and st[-1] > digit:
                st.pop()
                k -= 1
            st.append(digit)
        if k > 0:
            st = st[:-k]
        ans = ''.join(st).lstrip('0')
        return ans if ans else "0"
