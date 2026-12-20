A Bloom filter is a small data structure that answers one question: "Is this item in the set?" It answers either "definitely not" or "probably yes". It uses very little memory, so you can keep it in RAM even for a very large set. Use one when you want to skip an expensive lookup, such as a disk read or a network call, for items that are not there.

## How it works

A Bloom filter is an array of m bits, all set to 0 at the start. It also uses k different hash functions. Each hash function turns an item into a position in the array.

- To add an item, compute its k positions and set those bits to 1.
- To check an item, compute its k positions. If any of those bits is 0, the item was never added. If all of them are 1, the item was probably added.

The answer "probably" comes from collisions. Other items may have set the same bits to 1, so an item that was never added can still find all its bits set. This is a **false positive**. A Bloom filter never gives a false negative: if it says "no", the answer is correct.

### A small example

Take a filter with 10 bits and 2 hash functions.

1. Add "cat". The hash functions give positions 2 and 7, so bits 2 and 7 become 1.
2. Add "dog". The hash functions give positions 4 and 7. Bit 4 becomes 1, and bit 7 is already 1.
3. Check "fox". The positions are 1 and 7. Bit 1 is 0, so "fox" is definitely not in the set.
4. Check "owl". The positions are 2 and 4. Both bits are 1, so the filter says "probably yes", but "owl" was never added. This is a false positive.

### Code

```python
import hashlib

class BloomFilter:
    def __init__(self, num_bits, num_hashes):
        self.num_bits = num_bits
        self.num_hashes = num_hashes
        self.bits = bytearray(num_bits)  # one byte per bit, for clarity

    def _positions(self, item):
        for i in range(self.num_hashes):
            digest = hashlib.sha256(f"{i}:{item}".encode()).hexdigest()
            yield int(digest, 16) % self.num_bits

    def add(self, item):
        for pos in self._positions(item):
            self.bits[pos] = 1

    def might_contain(self, item):
        return all(self.bits[pos] for pos in self._positions(item))
```

A real implementation packs 8 bits into each byte and uses a faster hash function, such as MurmurHash.

## How much memory it needs

The size depends on the number of items (n) and the false positive rate (p) that you accept. It does not depend on the size of each item. The formulas are:

- bits needed: m = −n × ln(p) / (ln 2)²
- best number of hash functions: k = (m / n) × ln 2

For a 1% false positive rate, you need about 9.6 bits per item and 7 hash functions. So for 10 million items:

- m = 10,000,000 × 9.6 = 96 million bits, which is about 12 MB.

A hash set that stores 10 million URLs of about 60 bytes each needs more than 600 MB.

## When to use one

Use a Bloom filter when most lookups are for items that are not in the set, and each real lookup is slow or costly. The filter answers "no" for those items, so the program skips the slow lookup.

- Cassandra, RocksDB, and other databases keep a Bloom filter for each data file on disk. Before the database reads a file to find a key, it checks the filter. If the filter says "no", the database does not read that file.
- A web crawler can check a Bloom filter to see if it has already visited a URL. A false positive means that the crawler skips a few new pages, which is often acceptable.
- Some CDNs store a file in the cache only on its second request. A Bloom filter records which files were requested once. This keeps files that people request only one time out of the cache.
- A program can check a local Bloom filter of known bad URLs. Only on a "probably yes" does it call the server to confirm.

## When not to use one

- You need an exact answer and cannot follow up with a real lookup. Then false positives cause wrong results.
- You need to delete items. A standard Bloom filter cannot delete, because clearing a bit can remove other items too. A counting Bloom filter or a cuckoo filter supports deletes.
- You need to list the items or get data back for each item. A Bloom filter stores only bits, so it cannot return the items.
- You don't know how many items you will add. If you add more items than you planned for, more bits become 1 and the false positive rate rises. For example, a filter sized for 1 million items at 1% has a false positive rate of about 16% at 2 million items. Scalable Bloom filters add new filters as the set grows.
