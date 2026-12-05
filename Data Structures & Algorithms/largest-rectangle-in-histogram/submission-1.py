class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        st = []
        maxi = 0
        n = len(heights)
        for i in range(n+1):
            while st and (i == n or heights[st[-1]] > heights[i]):
                h = heights[st.pop()]
                if st:
                    left = st[-1]
                else:
                    left = -1
                width = i - left - 1
                area = h * width
                maxi = max(maxi,area)
            if i < n:
                st.append(i)
        return maxi