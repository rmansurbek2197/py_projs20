class PeekableIterator:
    def __init__(self, iterator):
        self.iterator = iterator
        self.buffer = []

    def __iter__(self):
        return self

    def __next__(self):
        if self.buffer:
            return self.buffer.pop(0)
        else:
            return next(self.iterator)

    def peek(self):
        if not self.buffer:
            try:
                self.buffer.append(next(self.iterator))
            except StopIteration:
                return None
        return self.buffer[0]

    def has_next(self):
        if self.buffer:
            return True
        try:
            next(self.iterator)
            self.buffer.append(next(self.iterator))
            return True
        except StopIteration:
            return False

def create_peekable_iterator(iterable):
    return PeekableIterator(iter(iterable))

class IteratorExample:
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        for item in self.data:
            yield item

data = [1, 2, 3, 4, 5]
peekable_iterator = create_peekable_iterator(data)

while peekable_iterator.has_next():
    print(peekable_iterator.peek())
    print(peekable_iterator.__next__())

peekable_iterator = create_peekable_iterator(data)
print(peekable_iterator.__next__())
print(peekable_iterator.peek())
print(peekable_iterator.__next__())
print(peekable_iterator.peek())
print(peekable_iterator.__next__())
print(peekable_iterator.peek())

iterator = iter(data)
peekable_iterator = PeekableIterator(iterator)
print(peekable_iterator.__next__())
print(peekable_iterator.peek())
print(peekable_iterator.__next__())