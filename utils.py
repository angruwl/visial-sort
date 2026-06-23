class SortStep:
    def __init__(self, array, compare_indices=None, swap_indices=None):
        self.array=array[:]
        self.compare_indices= compare_indices or []
        self.swap_indices= swap_indices or []
        
    