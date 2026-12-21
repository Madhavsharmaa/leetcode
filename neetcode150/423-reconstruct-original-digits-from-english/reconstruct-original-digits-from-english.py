class Solution:
    def originalDigits(self, s: str) -> str:
        from collections import Counter

        c = Counter(s)
        counts = [0] * 10

        # Digits identified by a unique letter
        counts[0] = c['z']
        counts[2] = c['w']
        counts[4] = c['u']
        counts[6] = c['x']
        counts[8] = c['g']

        # Digits identified after removing the above
        counts[1] = c['o'] - counts[0] - counts[2] - counts[4]
        counts[3] = c['h'] - counts[8]
        counts[5] = c['f'] - counts[4]
        counts[7] = c['s'] - counts[6]
        counts[9] = c['i'] - counts[5] - counts[6] - counts[8]

        return "".join(str(d) * counts[d] for d in range(10))