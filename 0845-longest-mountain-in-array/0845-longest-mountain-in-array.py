class Solution(object):
    def longestMountain(self, arr):
        n = len(arr)
        max_length=0

        for i in range(1, n - 1):

            if arr[i] > arr[i - 1] and arr[i] > arr[i + 1]:

                left = i
                right = i

                while left > 0 and arr[left] > arr[left - 1]:
                    left -= 1

                while right < n - 1 and arr[right] > arr[right + 1]:
                    right += 1

                current_length = right - left + 1
                max_length=max(current_length, max_length)


        return max_length