#naive search

def naive_search(text, pattern):
    for i in range(len(text) - len(pattern) + 1):
        match = True
        for j in range(len(pattern)):
            if text[i+j] != pattern[j]:
                match = False
                break
        if match:
            return i
    return -1

print(naive_search("AABAACAADAABAABA", "AABA"))


#lcs

def lcs(a, b):
    m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]

    for i in range(m):
        for j in range(n):
            if a[i] == b[j]:
                dp[i+1][j+1] = dp[i][j] + 1
            else:
                dp[i+1][j+1] = max(dp[i][j+1], dp[i+1][j])

    return dp[m][n]

print(lcs("ABCBDAB", "BDCABA"))


#activity selection

def activity_selection(start, finish):
    activity = sorted(zip(start, finish), key=lambda x: x[1])
    selected = [activity[0]]

    for i in range(1, len(activity)):
        if activity[i][0] >= selected[-1][1]:
            selected.append(activity[i])

    return selected

print(activity_selection([1,3,0,5,8,5],[2,4,6,7,9,9]))
