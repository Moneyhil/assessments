# Debugged Code

def filter_numbers(data, threshold=5):
    # Fixed Bug 1: Added proper indentation
    result = []

    for num in data:
        # Fixed Bug 2: Added missing colon
        if num > threshold:
            result.append(num)

    return result


def multiply(value, factor=2):
    # Fixed Bug 3: Avoid type error by enforcing numeric multiplication only
    if isinstance(value, (int, float)) and isinstance(factor, (int, float)):
        return value * factor
    else:
        return str(value) * int(factor)  # allows string × int safely


def compute_stats(values):
    # Fixed Bug 4: Correct average formula
    avg = sum(values) / len(values)

    return {
        "sum": sum(values),
        "average": avg,
        # Fixed Bug 5: Corrected function name
        "min": min(values)
    }


class Processor:
    def __init__(self, data):
        self.data = data

    def apply(self, func):
        results = []
        for item in self.data:
            # Fixed Bug 6: Correct function call
            results.append(func(item))
        return results

    def get_first(self):
        # Fixed Bug 7: Add empty list check
        if not self.data:
            return None
        return self.data[0]


# Fixed Bug 8: Added correct threshold value
filtered = filter_numbers([1, 2, 3, 10, 20], threshold=5)
print("Filtered:", filtered)

p = Processor([1, 2, 3])
print("Processed:", p.apply(lambda x: x * 2))

print("Stats:", compute_stats([5, 10, 15]))
print("Multiply:", multiply("hi", 2))
