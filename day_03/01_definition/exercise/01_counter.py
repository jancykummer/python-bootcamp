# Counter class
# attribute: count
# add, sub

class Counter:
        def __init__(self, count):
            self.count = count

        # Plus one to count
        def add(self):
            self.count += 1

        # Minus one to count
        def sub(self):
            self.count -= 1

counter = Counter(10)
counter.add()
print(counter.count)