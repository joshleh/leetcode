class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        output = []
        arr = []

        for i in range(1, n+1):
            if arr == target:
                break
            if i not in target:
                output.append("Push")
                output.append("Pop")
            else:
                output.append("Push")
                arr.append(i)

        return output