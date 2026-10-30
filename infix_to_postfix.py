#거듭제곱이 틀리게 나옴, 거듭제곱에 대해서는 오른쪽부터 계산할수 있도록 수정
class InfixToPostfix:

    def tokenization(self, expression):
        return list(expression.replace(" ", ""))

    def is_operand(self, token):
        return token.isalnum()

    def precedence(self, token): #파이썬의 문법적인 특징 때문에 클래스 안에 그대로 둔 채로 self만 쏙 빼면 에러가 납니다.
        if token in ('*', '/'): return 2
        if token in ('+', '-'): return 1
        if token == '^': return 3
        return 0

    def infix_to_postfix(self, expression):
    
        self.stack = [] # Reset stack
        self.output = [] # Reset output

        expression = self.tokenization(expression) #연산자는 분리하고 연속된 숫자는 하나로 합치기
        for token in expression:
            if self.is_operand(token): #피연산자인지 확인하는 메소드
                self.output.append(token) #피연산자는 바로 아웃풋으로
            elif token == '(':
                self.stack.append(token)
            elif token == ')':
                while self.stack and self.stack[-1] != '(':
                    self.output.append(self.stack.pop())
                self.stack.pop() # pop '('
            else: # 괄호 닫히기 전 연산자들 아웃풋으로 
                while self.stack and self.precedence(self.stack[-1]) >= self.precedence(token):
                    self.output.append(self.stack.pop())
                self.stack.append(token)

        while self.stack:
            self.output.append(self.stack.pop())

        return self.output


converter = InfixToPostfix() #위에서 만든 클래스를 이용해서 객체 생성
exp = input("중위표기식 입력: ")
print(converter.infix_to_postfix(exp))   

