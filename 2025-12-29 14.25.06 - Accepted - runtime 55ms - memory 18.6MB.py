class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # Iterate from right to left, tracking max seen so far
        # Time: O(n), Space: O(1) - modify in place
        max_right = -1
        for i in range(len(arr) - 1, -1, -1):
            new_val = max_right
            max_right = max(max_right, arr[i])
            arr[i] = new_val
        return arr