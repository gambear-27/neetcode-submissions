class Solution:

    def encode(self, strs: list[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)) + "#" + s)
        return "".join(res)

    def decode(self, s: str) -> list[str]:
        res = []
        i = 0
        while i < len(s):
            # find the '#' that ends the length
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])

            # string starts right after '#'
            start = j + 1
            res.append(s[start:start + length])

            # move to the next header
            i = start + length
        return res