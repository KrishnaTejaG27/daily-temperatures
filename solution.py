"""
Problem:
Daily Temperatures

Difficulty:
Medium

Approach:
Use a monotonic decreasing stack that stores indices.

Whenever a warmer temperature is found,
pop indices and calculate the number of waiting days.

Time Complexity:
O(n)

Space Complexity:
O(n)
"""


class Solution:
    def dailyTemperatures(self, temperatures):

        answer = [0] * len(temperatures)

        stack = []

        for current_day, current_temp in enumerate(temperatures):

            while stack and current_temp > temperatures[stack[-1]]:

                previous_day = stack.pop()

                answer[previous_day] = current_day - previous_day

            stack.append(current_day)

        return answer


if __name__ == "__main__":

    temperatures = [73,74,75,71,69,72,76,73]

    solution = Solution()

    print(solution.dailyTemperatures(temperatures))
