# Hour and Minute Hands Angle (Medium)
# https://www.geeksforgeeks.org/problems/angle-between-hour-and-minute-hand0545/1
class Solution:
    def getAngle(self, s: str) -> float:
        h = int(s[:2]) % 12
        m = int(s[3:])
        hour_angle = 30 * h + 0.5 * m
        minute_angle = 6 * m
        diff = abs(hour_angle - minute_angle)
        return min(diff, 360 - diff)
