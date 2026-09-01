class MinHeap:
    def __init__(self):
        self.heap = []

    def _has_higher_distance(self, airport1, airport2):
        return airport1[1] > airport2[1]

    def _has_lower_distance(self, airport1, airport2):
        return airport1[1] < airport2[1]
    
    def insert(self, item):
        self.heap.append(item)
        self.heapify_up(len(self.heap) - 1)

    def extract_min(self):
        if len(self.heap) == 0:
            return None
        if len(self.heap) == 1:
            min_value = self.heap.pop()
        else:
            min_value = self.heap[0]
            self.heap[0] = self.heap.pop()
            self.heapify_down(0)
        return min_value
    
    def heapify_up(self, index):
        node = self.heap[index]
        while index > 0:
            parent_index = self.parent(index)
            parent = self.heap[parent_index]
            if self._has_lower_distance(node, parent):
                # swap
                self.heap[index] = self.heap[parent_index]
                index = parent_index
            else:
                break
        self.heap[index] = node
    
    def heapify_down(self, index):
        node = self.heap[index]
        current_index = index
        while True:
            child_index = self.lower_distance_child_index(current_index)
            if child_index is None:
                break
            if self._has_higher_distance(node, self.heap[child_index]):
                self.heap[current_index] = self.heap[child_index]
                current_index = child_index
            else:
                break
        self.heap[current_index] = node

    def lower_distance_child_index(self, index):
        left_index = self.left_child(index)
        right_index = self.right_child(index)
        if left_index >= len(self.heap):
            return None
        if right_index >= len(self.heap):
            return left_index
        if self._has_lower_distance(self.heap[left_index], self.heap[right_index]):
            return left_index
        else:
            return right_index

    # utility methods to get parent, left child, and right child indices
    def parent(self, index):
        return (index - 1) // 2

    def left_child(self, index):
        return 2 * index + 1

    def right_child(self, index):
        return 2 * index + 2


class PriorityQueue:
    def __init__(self):
        self.queue = MinHeap()

    def insert(self, airport_code, distance):
        self.queue.insert((airport_code, distance))

    def extract_min(self):
        min_pair = self.queue.extract_min()
        if min_pair is None:
            return None

        min_airport, min_distance = min_pair
        return min_airport, min_distance