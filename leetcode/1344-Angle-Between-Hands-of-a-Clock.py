"""
Problem:    1344. Angle Between Hands of a Clock (https://leetcode.com/problems/angle-between-hands-of-a-clock/)

Difficulty: Medium
Approach:   Divide the minutes by 60 to get how far the hour hand has moved through its five-minute gap. Multiply that fraction by 5 and add it to the hour converted to minute marks (hour % 12 * 5). Take the absolute distance between the two hands and multiply by 6, since each minute mark is 6 degrees. Return the smaller of that angle and 360 minus it, whichever way around the clock is shorter.
Time:       O(1)
Space:      O(1)
"""


class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        frac = minutes / 60
        print(frac)
        minuteH = (hour % 12) * 5 + (frac * 5)
        print(minuteH)
        degree = abs(minuteH - minutes) * 6
        return min(360 - degree, degree)
