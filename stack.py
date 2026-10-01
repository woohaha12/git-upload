def evaluate_postfix(exp): #exp라는 배열을 받아서 후위표기식 계산
    s = [] #담아둘 리스트(스택) 생성
    for i in range (len(exp)):
        ch = exp[i]
        if ch != "+" and ch != "-" and ch != "*" and ch != "/" : #숫자면 스택에 삽입
            s.append(int(ch))
        else :  #연산자이면 피연산자를 스택에서 팝
            op2 = s.pop()
            op1 = s.pop()

        if ch == "+" :  #연산을 수행하고 스택에 저장
            s.append(op1 + op2)
        elif ch == "-" :
            s.append(op1 - op2)
        elif ch == "*" :
            s.append(op1 * op2)
        elif ch == "/" :
            s.append(op1 / op2)
    return s.pop() #스택에서 꺼내서 최종 결과만 반환

exp = input("후위표기식 입력: ")
print("계산 결과: ", evaluate_postfix(exp)) #결과 출력