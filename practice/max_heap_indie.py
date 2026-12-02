class MaxHeap:
    """A simple max heap implementation for integer values."""

    def __init__(self) -> None:
        self.heap: list[int] = []

    def insert(self, value: int) -> None:
        self.heap.append(value)
        index = len(self.heap) - 1

        while index > 0:
            parent = (index - 1) // 2

            if self.heap[parent] >= self.heap[index]:
                break

            self.heap[parent], self.heap[index] = self.heap[index], self.heap[parent]
            index = parent

    def extract_max(self) -> int | None:
        if not self.heap:
            return None

        maximum = self.heap[0]

        if len(self.heap) == 1:
            self.heap.pop()
            return maximum

        self.heap[0] = self.heap.pop()
        index = 0

        while True:
            left = 2 * index + 1
            right = 2 * index + 2

            if left >= len(self.heap):
                break

            largest = right if right < len(self.heap) and self.heap[right] > self.heap[left] else left

            if self.heap[index] >= self.heap[largest]:
                break

            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            index = largest

        return maximum

    def peek(self) -> int | None:
        return self.heap[0] if self.heap else None

    def __len__(self) -> int:
        return len(self.heap)

    def __str__(self) -> str:
        return str(self.heap)


def main():
    heap = MaxHeap()

    for value in [10, 4, 15, 20, 8]:
        heap.insert(value)

    print("Heap:", heap)

    while heap:
        print("Max:", heap.extract_max())


if __name__ == "__main__":
    main()
