def solution(board):
    # BFS로 푸는 문제인줄 알았는데 사실 다익스트라(DP)였음...
    # 2차원 배열에서 움직이는 것은 같지만
    # heap을 사용하는 것과 q에 넣는 조건이 까다로운 문제
    import heapq
    
    n = len(board)
    dx = (1,0,-1,0)
    dy = (0,1,0,-1)
    
    INF = 600 * n * n
    # visited[x][y][d]: [x][y]에 각 4가지 방향마다 cost 저장
    # visited[0][1][0] = 100 ([0][0]에서 [1][0]으로 100만큼 써서 도착)
    visited = [[[INF]*4 for _ in range(n)] for _ in range(n)]
    
    # 출발점으로 다시 돌아가지 않도록 최솟값으로 초기화
    visited[0][0][0] = 0
    visited[0][0][1] = 0
    visited[0][0][2] = 0
    visited[0][0][3] = 0
    
    # [0][1] 또는 [1][0]이 벽으로 막혀있을 경우를 감안하여 출발 방향과 cost를 각각 추가
    q = []
    if board[0][1] == 0:
        heapq.heappush(q, (100,0,1,1))
        visited[0][1][1] = 100
    if board[1][0] == 0:
        heapq.heappush(q, (100,1,0,0))
        visited[1][0][0] = 100
        
    answer = []
    while q:
        cost, x, y, curr_d = heapq.heappop(q)
            
        # 같은 방향으로 가는 걸 먼저 계산
        nx, ny = x + dx[curr_d], y + dy[curr_d]
        if 0 <= nx < n and 0 <= ny < n and board[nx][ny] == 0:
            # 이전에 계산한 결과보다 현재 cost로 가는 경우가 더 작다면 갱신
            # 직진으로 가는 것이므로 100 추가
            if cost + 100 < visited[nx][ny][curr_d]:
                heapq.heappush(q, (cost+100, nx,ny,curr_d))
                visited[nx][ny][curr_d] = cost + 100
        
        # 코너 방향으로 가는 것 계산
        for d in range(4):
            nx, ny = x + dx[d], y + dy[d]
            
            if 0 <= nx < n and 0 <= ny < n and board[nx][ny] == 0:
                # 코너 꺾어서 가는 것이므로 100+500 추가
                if d != curr_d and cost + 600 < visited[nx][ny][d]:
                    heapq.heappush(q, (cost+600,nx,ny,d))
                    visited[nx][ny][d] = cost + 600
                    
    return min(visited[n-1][n-1])
