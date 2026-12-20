A Bloom filter is a small data structure that answers one question: "Is this item in my set?" It gives one of two answers: "definitely not in the set" or "probably in the set." It uses very little memory, much less than storing the items themselves. Use one when you need to skip expensive lookups for items that don't exist, and when a small rate of wrong "yes" answers is acceptable.

## How it works

A Bloom filter uses two parts:

- An array of bits, which are values that are either 0 or 1. All bits start at 0.
- A few hash functions. A hash function takes an input, such as the word "apple", and turns it into a number. It always gives the same number for the same input. Different inputs usually give different numbers that look random.

To add an item, run it through each hash function. Each function gives a position in the bit array. Set the bits at those positions to 1.

To check an item, run it through the same hash functions and look at those positions. If any of the bits is 0, the item was never added, so the answer is "definitely not." If all of the bits are 1, the answer is "probably yes."

## A small example

Take an array of 10 bits and 2 hash functions.

1. Add "apple". The hash functions give positions 2 and 7. Set bits 2 and 7 to 1.
2. Add "pear". The hash functions give positions 4 and 7. Set bit 4 to 1. Bit 7 is already 1.
3. Check "plum". The hash functions give positions 3 and 7. Bit 3 is 0, so "plum" is definitely not in the set.
4. Check "grape". The hash functions give positions 2 and 4. Both bits are 1, so the filter says "probably yes." But "grape" was never added. Bits 2 and 4 were set by "apple" and "pear." This wrong "yes" is called a false positive.

A Bloom filter never gives a false negative. If an item was added, its bits are always 1, so the filter never says "definitely not" for it.

## Code sample

```python
import hashlib

class BloomFilter:
    def __init__(self, size, num_hashes):
        self.size = size
        self.num_hashes = num_hashes
        self.bits = [0] * size

    def _positions(self, item):
        for i in range(self.num_hashes):
            digest = hashlib.sha256(f"{i}:{item}".encode()).hexdigest()
            yield int(digest, 16) % self.size

    def add(self, item):
        for pos in self._positions(item):
            self.bits[pos] = 1

    def might_contain(self, item):
        return all(self.bits[pos] for pos in self._positions(item))

bf = BloomFilter(size=1000, num_hashes=7)
bf.add("alice@example.com")
print(bf.might_contain("alice@example.com"))  # True
print(bf.might_contain("bob@example.com"))    # almost certainly False
```

A real implementation stores the bits in a packed bit array and uses faster hash functions, but the logic is the same.

## How much memory it needs

You choose the size from two numbers: how many items you expect to add, and what false positive rate you accept. A useful rule: for a 1% false positive rate, you need about 9.6 bits per item and about 7 hash functions. For example, 1 million items at 1% need about 9.6 million bits, which is about 1.2 MB. If you stored 1 million email addresses directly, you would need tens of megabytes.

Each time you divide the false positive rate by 10, you need about 4.8 more bits per item. So 0.1% needs about 14.4 bits per item.

## When to use one

Use a Bloom filter when a real lookup is slow or expensive and most lookups are for items that don't exist. The filter answers "definitely not" from memory, so you do the slow lookup only when it says "probably yes." Some examples:

- A database stores data in many files on disk. Before it reads a file to look for a key, it checks a Bloom filter for that file. If the filter says "definitely not," the database skips the disk read.
- A web cache can skip storing pages that only one user ever requested. It adds each URL to a Bloom filter on the first request and stores the page only when the URL appears a second time.
- A sign-up form can check whether a username might be taken before it queries the user database.

## When not to use one

- You need an exact answer every time and can't do a follow-up check to catch false positives.
- You need to list the items in the set or retrieve data about them. A Bloom filter stores only bits, so you can't get the items back.
- You need to remove items. Setting a bit back to 0 could also remove other items that share that bit. A variant called a counting Bloom filter stores a small counter in place of each bit to allow deletion, but it uses several times more memory.
- The set is small. A normal hash set uses little memory in that case and gives exact answers.
- You add many more items than you planned for. The false positive rate rises as more bits turn to 1, so size the filter for your largest expected count.
