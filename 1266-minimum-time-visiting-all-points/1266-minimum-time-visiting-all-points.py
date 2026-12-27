class Solution(object):
    def minTimeToVisitAllPoints(self, points):
        total_time=0
        for i in range(len(points)-1):
            x1 = points[i][0]
            y1 = points[i][1]

            x2 = points[i + 1][0]
            y2 = points[i + 1][1]

            horizontal = abs(x2 - x1)
            vertical = abs(y2 - y1)

            total_time += max(horizontal, vertical)

        return total_time