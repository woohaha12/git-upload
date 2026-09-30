class Node: #노드 생성
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        # 첫번째노드와마지막노드를가리킨다.
        # 리스트가비어있으면둘다None이다.
        self.head = None
        self.tail = None

    def insert_first(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        new_node.next = self.head #리스트에 이미 노드가 있는경우 새 노드의 뒤를 기존의 헤드와 연결
        self.head.prev = new_node # 기존의 헤드의 이전 노드를 새 노드로 연결
        self.head = new_node # 새 노드를 헤드로 설정

    def insert_last(self, data):
        new_node = Node(data)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
            return
        new_node.prev = self.tail #리스트에 이미 노드가 있는경우 새 노드의 앞을 기존의 테일과 연결
        self.tail.next = new_node # 기존의 테일의 다음 노드를 새 노드
        self.tail = new_node # 새 노드를 테일로 설정

    def search(self, data):
        current = self.head #앞에서부터
        while current is not None:
            if current.data == data: # 찾는다 찾으면
                return current # 해당 노드를 반환
            current = current.next # 다음 노드로 이동
        return None # 찾지 못하면 None 반환

    def insert_after(self, target, data):
        # target값을가진첫번째노드를찾아
        # 그노드의바로뒤(다음)에새로운노드를삽입한다.
        current = self.search(target)
        if current is None:
            print("target값을 가진 노드를 찾을 수 없습니다.")
            return # target값을 가진 노드가 없으면 아무 작업도 하지 않음
        new_node = Node(data)
        new_node.prev = current # 새 노드의 이전 노드를 현재 노드로 설정
        new_node.next = current.next # 새 노드의 다음 노드를 현재 노드의 다음 노드로 설정
        if current.next is not None: # 현재 노드의 다음 노드가 존재하면
            current.next.prev = new_node # 현재 노드의 다음 노드의 이전 노드를 새 노드로 설정(current = new_node는 연결이 안됨)
        else: # 현재 노드가 마지막 노드인 경우
            self.tail = new_node # 새 노드를 tail로 설정
        current.next = new_node # 현재 노드의 다음 노드를 새 노드로 설정

    def delete_first(self):
        if self.head is None:
            return # 리스트가 비어있으면 아무 작업도 하지 않음 
        if self.head == self.tail: # 리스트에 노드가 하나만 있는 경우
            self.head = None
            self.tail = None
            return      
        else: # 리스트에 노드가 두 개 이상 있는 경우
            self.head = self.head.next # head를 다음 노드로 이동
            self.head.prev = None # 새로운 head의 이전 노드를 None으로 설정

    def delete_last(self):
        # 리스트의마지막노드를삭제한다.
        if self.tail is None:
            return
        if self.tail == self.head: # 리스트에 노드가 하나만 있는 경우
            self.tail = None
            self.head = None
        else: 
            self.tail = self.tail.prev
            self.tail.next = None

    def delete(self, data):
        # data값을가진첫번째노드를찾아삭제한다.
        # 해당값이없으면아무작업도하지않는다.
        current = self.search(data)
        if current is None:
            print("data값을 가진 노드를 찾을 수 없습니다.")
            return # data값을 가진 노드가 없으면 아무 작업도 하지 않음
        if current == self.head:
            self.delete_first() # 삭제할 노드가 head인 경우
        elif current == self.tail:
            self.delete_last() # 삭제할 노드가 tail인 경우      
        else: # 삭제할 노드가 head나 tail이 아닌 경우
            current.prev.next = current.next # 삭제할 노드의 이전 노드의 다음 노드를 삭제할 노드의 다음 노드로 연결
            current.next.prev = current.prev

    def print_forward(self):
        # head부터tail방향으로모든데이터를출력한다.
        current = self.head
        while current is not None: #헤드부터 끝까지
            print(current.data, end=' ')
            current = current.next
        
    def print_backward(self):
        # tail부터head방향으로모든데이터를출력한다.
        current = self.tail
        while current is not None: #테일부터 끝까지
            print(current.data, end=' ')
            current = current.prev

L = DoublyLinkedList()
L.insert_first(20)
L.insert_first(10)
L.insert_last(30)
L.insert_last(40)

L.print_forward()
L.print_backward()
L.insert_after(20, 25)  # Output: 10 20 25
L.print_forward()  # Output: 10 20 25 30 40
