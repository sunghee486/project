class MyIterator:
    def __init__(self):
        self.data = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.data >= 1000:
            raise StopIteration
        result = self.data * self.data
        self.data += 1
        return result

# gen = (i * i for i in range(1, 1000))
