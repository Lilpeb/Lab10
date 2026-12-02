# Problem-solving practice 2 (competition / LeetCode style) - a step up in difficulty.
#
# Most of these are natural fits for a STACK or a QUEUE (this week's data structures).
#
# For EACH problem, work out your problem-solving OUTLINE first - restate the problem,
# try a small example by hand, and sketch your approach - BEFORE you write or generate
# any code. You may use an AI assistant to help implement your plan (see the README),
# but do the thinking first.
#
# Do not rename the functions - the tests use these names.


def eval_rpn(tokens):
    # Outline (write your plan here first):
    #   1. Initialize an empty stack.
    #   2. For each token in the list:
    #       a. If it's a number, push it onto the stack.
    #       b. If it's an operator, pop two numbers from the stack, apply the operator,
    #          and push the result back onto the stack.
    #   3. Return the final value on the stack.

    # TODO: `tokens` is a list of strings in Reverse Polish Notation - either an integer
    #   or one of the operators "+", "-", "*", "/". Evaluate it and return the integer
    #   result. Division should truncate toward zero (int(a / b)).
    #   Example: ["2","1","+","3","*"]  ->  9

    stack = []
    for token in tokens:
        if token in "+-*/":
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:  # token == "/"
                stack.append(int(a / b))
        else:
            stack.append(int(token))
    return stack[0]


def decode_string(s):
    # Outline:
    #  1. Initialize an empty stack and a current string.
    # 2. Iterate through each character in the string:
    #    a. If it's a digit, build the current number (k).
    #   b. If it's a letter, append it to the current string.
    #   c. If it's '[', push the current string and k onto the stack,
    #      then reset the current string and k.
    #   d. If it's ']', pop from the stack to get the last string and
    #      the last k, then repeat the current string k times and append it to the last string.
    
    # TODO: decode a string written with the rule k[encoded], meaning `encoded` repeated
    #   k times. The brackets can be nested.
    #   Example: "3[a2[c]]"  ->  "accaccacc"

    stack = []
    current_string = ""
    k = 0
    for char in s:
        if char.isdigit():
            k = k * 10 + int(char)  # build the number k
        elif char == '[':
            stack.append((current_string, k))
            current_string = ""
            k = 0
        elif char == ']':
            last_string, last_k = stack.pop()
            current_string = last_string + current_string * last_k
        else:
            current_string += char
    return current_string


def daily_temperatures(temps):
    # Outline:
    #   1. Initialize an empty stack to keep track of indices of temperatures.
    #   2. Initialize a result list with zeros, same length as temps.
    #   3. For each day, resolve earlier days on the stack when its temperature is warmer.
    #   4. Return the result list.

    # TODO: for each day, return how many days you'd wait for a WARMER temperature.
    #   Put 0 if no warmer day ever comes.
    #   Example: [73,74,75,71,69,72,76,73]  ->  [1,1,4,2,1,1,0,0]
    stack = []
    result = [0] * len(temps)

    for day, temperature in enumerate(temps):
        while stack and temperature > temps[stack[-1]]:
            waiting_day = stack.pop()
            result[waiting_day] = day - waiting_day
        stack.append(day)

    return result


def num_islands(grid):   # Part 4 - stretch (optional)
    # Outline:
    #   1. Initialize a counter for islands.
    #   2. Iterate through each cell in the grid.
    #   3. If the cell is "1", increment the island counter and perform a depth-first search to mark all connected "1"s as visited.
    #   4. Return the island counter.
    # TODO: `grid` is a list of equal-length strings of "1" (land) and "0" (water).
    #   Count the islands - groups of "1"s connected up/down/left/right (not diagonally).
    #   Example: ["11000","11000","00100","00011"]  ->  3
    island_count = 0
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    def dfs(i, j):
        if 0 <= i < rows and 0 <= j < cols and grid[i][j] == "1":
            grid[i] = grid[i][:j] + "0" + grid[i][j+1:]  # Mark as visited
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == "1":
                island_count += 1
                dfs(i, j)

    return island_count


def main():
    # Optional scratch space - try your functions here, then run: python lab10.py
    # print(eval_rpn(["2", "1", "+", "3", "*"]))   # 9
    pass


if __name__ == "__main__":
    main()
