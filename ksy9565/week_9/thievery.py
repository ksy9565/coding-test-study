def solution(money):
    answer = 0
    # 마지막 집을 고르려면 첫번째 집을 고르면 안됨.
    # 마지막 집을 고르지 않는다. -> 첫번째 집을 고르거나 고르지 않거나
    # 마지막 집을 고른다 -> 첫번째 집을 제외하고 계산
    # i번째 집을 고르면 i-1번째 집을 못 고르므로 최댓값 = dp[i-2] + money[i]
    # i번째 집을 고르지 않으면 i-1번째 집을 고를 수 있으므로 최댓값 = dp[i-1]
    # 따라서 dp[i] = max(dp[i-2]+money[i], dp[i-1])
    
    n = len(money)
    # 마지막 집을 고르지 않는 경우
    dp0 = [0]*n
    dp0[0] = money[0]
    dp0[1] = max(money[0], money[1])
    
    for i in range(2, n-1):
        dp0[i] = max(dp0[i-2]+money[i], dp0[i-1])
    
    # 마지막 집을 고르는 경우
    dp = [0]*n
    dp[0] = 0
    dp[1] = money[1]
    
    for i in range(2, n):
        dp[i] = max(dp[i-2]+money[i], dp[i-1])
    
    return max(dp0[-2], dp[-1])
