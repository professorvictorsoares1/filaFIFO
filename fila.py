# fila.py

from collections import deque
from dataclasses import dataclass
from typing import Deque, Optional

@dataclass
class Cliente:
    nome: str
    pedido: Optional[str] = None

class FilaFIFO:

    def __init__(self) -> None:
        self._dados: Deque[Cliente] = deque()

    def enqueue(self, cliente: Cliente) -> None:
        self._dados.append(cliente)

    def dequeue(self) -> Cliente:
        if self.is_empty():
            raise IndexError('A fila está vazia. Não tem nenhum cliente na vez')
        return self._dados.popleft()

    def is_empty(self) -> bool:
        return len(self._dados) == 0

    def peek(self) -> Cliente:
        if self.is_empty():
            raise IndexError('A fila está vazia. Não tem nenhum cliente na vez')
        return self._dados[0]

    def size(self) -> int:
        return len(self._dados)

    def listar(self) -> list[Cliente]:
        return list(self._dados)

    def clear(self) -> None:
        self._dados.clear()

