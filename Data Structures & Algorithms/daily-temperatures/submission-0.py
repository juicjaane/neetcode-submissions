class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        wait_stack = []
        result = [0] * len(temperatures)
        for day, temperature in enumerate(temperatures):
            while wait_stack and temperature> temperatures[wait_stack[-1]]:
                past = wait_stack.pop()
                result[past] = day - past
            wait_stack.append(day)
        return result