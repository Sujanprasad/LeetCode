class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        r=set()   
        for i in bulbs:
            if i in r:
                r.remove(i)
            else:
                r.add(i)

        return sorted(r)