class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        output = []
        j = 0

        for i in range(1, n+1):
            if j == len(target):
                return output
            elif target[j] != i:
                output.append("Push")
                output.append("Pop")
            else:
                output.append("Push")
                j += 1

        return output