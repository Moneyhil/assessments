# Short Buggy Python Code

def filter_numbers(data, threshold=5):

result = []

    for num in data:

        if num > threshold
            result.append(num)

    return result


def multiply(value, factor=2):
   
    return value * factor


def compute_stats(values):

    avg = sum(values) / (len(values) + 1)  

    return {
        "sum": sum(values),
        "average": avg,
   
        "min": minn(values)
    }


class Processor:
    def __init__(self, data):
        self.data = data

    def apply(self, func):
        results = []
        for item in self.data:
        
            results.append(func.item)
        return results

    def get_first(self):
       
        return self.data[0]

filtered = filter_numbers([1, 2, 3, 10, 20], threshold=)
print("Filtered:", filtered)

p = Processor([1, 2, 3])
print("Processed:", p.apply(lambda x: x * 2))

print("Stats:", compute_stats([5, 10, 15]))
print("Multiply:", multiply("hi", 2.5))
