def solution(expression):
    # 문자열 입력을 int와 str로 구분하여 추가
    # '100*50'에서 '100'과 '50'은 int로, '*'는 str로
    # e_list = [100, '*', 50]
    num = ""
    e_list = []
    for c in expression:
        if c.isdigit(): # 숫자이면 num 뒤에 붙임(아직 문자열 상태)
            num += c
        else: # 숫자가 아니면 다음 조건 실행
            # num이 비어있지 않으면, int(num)을 e_list에 추가 후 num은 초기화
            # 연산자는 str 상태 그대로 e_list에 추가
            if num:
                e_list.append(int(num))
                num = ""
            e_list.append(c)
    e_list.append(int(num)) # 입력이 항상 숫자로 끝나므로 for문 종료 후 마지막 num 추가
    
    # + 연산만을 수행하는 함수
    # 연산에 사용된 피연산자 및 연산자는 사라지고, 결과값만 남음
    # [1,'*',2,'+',3,'-',4]라면 [1,'*',5,'-',4]이 됨
    def plus(e):
        i = 0
        while i < len(e): 
            if e[i] == '+':
                r = e[i-1] + e[i+1]
                e = e[:i-1] + [r] + e[i+2:]
                i = max(0, i-1)
            i += 1
        return e
    
    # - 연산만 수행하는 함수
    def minus(e):
        i = 0
        while i < len(e): 
            if e[i] == '-':
                r = e[i-1] - e[i+1]
                e = e[:i-1] + [r] + e[i+2:]
                i = max(0, i-1)
            i += 1
        return e
    
    # * 연산만 수행하는 함수
    def times(e):
        i = 0
        while i < len(e): 
            if e[i] == '*':
                r = e[i-1] * e[i+1]
                e = e[:i-1] + [r] + e[i+2:]
                i = max(0, i-1)
            i += 1
        return e
    
    # 위 함수들을 배열에 추가하여 for문으로 반복 사용할 것임
    funcs = [plus, minus, times]
    
    m = 0 # 모든 연산 순서 중 절댓값이 가장 큰 값을 저장
    for i in range(3):
        for j in range(3):
            for k in range(3):
                if i != j and j != k and k != i:
                    result = funcs[i](e_list[:])
                    result = funcs[j](result)
                    result = funcs[k](result)
                    
                    m = max(m, abs(result[0]))
                
        
    return m
