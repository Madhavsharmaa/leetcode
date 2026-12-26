class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        stones.sort()

        while len(stones)>1:
            stones.sort()
            maxx=stones[-1]
            s_maxx=stones[-2]

            stones.pop()
            stones.pop()

            if maxx==s_maxx:
                continue
            else:
                maxx=maxx-s_maxx
                stones.append(maxx)

        if not stones:
            return 0
        return stones[0]

        