from utils import SortStep
class BubbleSort:
    def __init__(self, data):
        self.data=data[:]
        self.compares=0
        self.swaps=0
        self.steps=[]

    def run_to_completion(self):
        arr=self.data[:]
        n=len(arr)

        self.steps.append(SortStep(arr))
        for i in range(n):
            for j in range(0, n-i-1):
                self.steps.append(SortStep(arr, compare_indices=[j, j+1]))
                self.compares+=1
                if arr[j]>arr[j+1]:
                    arr[j], arr[j+1]=arr[j+1], arr[j]
                    self.swaps+=1
                    self.steps.append(SortStep(arr, swap_indices=[j, j+1]))
        self.steps.append(SortStep(arr))
        return self.steps
        
class InsertionSort:
    def __init__(self, data):
        self.data=data[:]
        self.compares=0
        self.swaps=0
        self.steps=[]
    
    def run_to_completion(self):
        arr=self.data[:]
        self.steps.append(SortStep(arr))

        for i in range(1, len(arr)):
            key=arr[i]
            j=i-1
            while j>=0 and arr[j]>key:
                self.steps.append(SortStep(arr, compare_indices=[j,j+1]))
                self.compares+=1

                arr[j+1]=arr[j]
                self.swaps+=1
                self.steps.append(SortStep(arr, swap_indices=[j,j+1]))
                j-=1
            arr[j+1]=key
            if j+1!=i:
                self.steps.append(SortStep(arr, swap_indices=[j+1,i]))

        self.steps.append(SortStep(arr))
        return self.steps
    
class MergeSort:
    def __init__(self, data):
        self.data=data[:]
        self.compares=0
        self.swaps=0
        self.steps=[]
    
    def run_to_completion(self):
        arr=self.data[:]
        self.steps.append(SortStep(arr))
        self.merge_sort(arr, 0, len(arr)-1)
        self.steps.append(SortStep(arr))
        return self.steps

    def merge_sort(self, arr, left, right):
        if left<right:
            mid=(left+right)//2
            self.merge_sort(arr, left, mid)
            self.merge_sort(arr, mid+1, right)
            self.merge(arr, left, mid, right)

    def merge(self, arr, left, mid, right):
        left_part=arr[left:mid+1]
        right_part=arr[mid+1:right+1]
        i=j=0
        k=left

        while i<len(left_part) and j<len(right_part):
            self.compares+=1
            self.steps.append(SortStep(arr, compare_indices=[left+i, mid+1+j]))
            if left_part[i]<=right_part[j]:
                arr[k]=left_part[i]
                i+=1
            else:
                arr[k]=right_part[j]
                j+=1
            self.swaps+=1
            self.steps.append(SortStep(arr, swap_indices=[k])) 
            k+=1
        while i<len(left_part):
            arr[k]=left_part[i]
            self.swaps+=1
            self.steps.append(SortStep(arr, swap_indices=[k]))
            i+=1
            k+=1

        while j<len(right_part):
            arr[k]=right_part[j]
            self.swaps+=1
            self.steps.append(SortStep(arr, swap_indices=[k]))
            j+=1
            k+=1

class QuickSort:
    def __init__(self, data):
        self.data=data[:]
        self.compares=0
        self.swaps=0
        self.steps=[]
    
    def run_to_completion(self):
        arr=self.data[:]
        self.steps.append(SortStep(arr))
        self.quick_sort(arr, 0, len(arr)-1)
        self.steps.append(SortStep(arr))
        return self.steps
    def quick_sort(self, arr, low, high):
        if low<high:
            pi=self.partition(arr, low, high)
            self.quick_sort(arr, low, pi-1)
            self.quick_sort(arr, pi+1, high)

    def partition(self, array, low, high):
        pivot =array[high]
        i=low-1
        for j in range(low, high):
            self.compares+=1
            self.steps.append(SortStep(array, compare_indices=[j, high]))

            if array[j]<=pivot:
                i+=1
                array[i], array[j]=array[j], array[i]
                self.swaps+=1
                self.steps.append(SortStep(array, swap_indices=[i,j]))

        array[i+1], array[high]=array[high], array[i+1]
        self.swaps+=1
        self.steps.append(SortStep(array, swap_indices=[i+1, high]))
        return i+1


    