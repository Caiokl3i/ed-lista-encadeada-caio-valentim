class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    # 1) Inserir elemento no início da lista
    def insert_beginning(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    # 2) Inserir elemento no final da lista
    def insert_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            pointer = self.head
            while pointer.next:
                pointer = pointer.next
            pointer.next = new_node
        self._size += 1

    # 3) Remover um elemento da lista
    def remove(self, value):
        if self.head is None:
            return False

        # caso o primeiro seja o valor
        if self.head.data == value:
            self.head = self.head.next
            self._size -= 1
            return True

        previous = self.head
        current = self.head.next

        while current:
            if current.data == value:
                previous.next = current.next
                self._size -= 1
                return True
            previous = current
            current = current.next

        return False

    # 4) Buscar um elemento na lista
    def search(self, value):
        pointer = self.head
        for i in range(self._size):
            if pointer.data == value:
                return i
            pointer = pointer.next
        return None

    # 5) Imprimir os elementos da lista
    def print_list(self):
        pointer = self.head
        elementos = []
        while pointer:
            elementos.append(str(pointer.data))
            pointer = pointer.next
        print(", ".join(elementos))

    # 6) Retornar o tamanho da lista
    def size(self):
        return self._size

    # 7) Verificar se a lista está vazia
    def is_empty(self):
        if self.head is None:
            return True
        return False

if __name__ == "__main__":
    print("Teste da lista encadeada \n")
    lista = LinkedList()

    # Teste is_empty e size (lista vazia)
    print("Lista vazia?", lista.is_empty())   # True
    print("Tamanho:", lista.size())           # 0

    # Teste insert_end
    lista.insert_end(10)
    lista.insert_end(20)
    lista.insert_end(30)
    print("\nDepois de insert_end(10), (20), (30):")
    lista.print_list()   # 10, 20, 30
    print("Tamanho:", lista.size())   # 3

    # Teste insert_beginning
    lista.insert_beginning(5)
    print("\nDepois de insert_beginning(5):")
    lista.print_list()   # 5, 10, 20, 30
    print("Tamanho:", lista.size())   # 4

    # Teste search
    print("\nPosição do 20:", lista.search(20))   # 2
    print("Posição do 99:", lista.search(99))    # None

    # Teste remove (meio da lista)
    lista.remove(20)
    print("\nDepois de remove(20):")
    lista.print_list()   # 5, 10, 30
    print("Tamanho:", lista.size())   # 3

    # Teste remove (início)
    lista.remove(5)
    print("\nDepois de remove(5):")
    lista.print_list()   # 10, 30

    # Teste is_empty (lista não vazia)
    print("\nLista vazia?", lista.is_empty())   # False