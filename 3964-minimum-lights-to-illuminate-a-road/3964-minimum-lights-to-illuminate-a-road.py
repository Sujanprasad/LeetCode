class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Mark existing bulb coverage
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                diff[r + 1] -= 1

        # Step 2: Count uncovered positions
        active = 0
        dark = 0
        ans = 0

        for i in range(n):
            active += diff[i]

            if active == 0:
                dark += 1
            else:
                ans += (dark + 2) // 3
                dark = 0

        # Handle remaining dark positions
        ans += (dark + 2) // 3

        return ans