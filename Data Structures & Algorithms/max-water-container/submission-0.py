class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        i,j= 0, len(heights)-1
        while i<j:
            width = j-i
            min_height = min(heights[j],heights[i])
            cur_area = width * min_height
            area = max(area,cur_area)
            if heights[i]<heights[j]:
                i+=1
            else:
                j-=1

        return area
        