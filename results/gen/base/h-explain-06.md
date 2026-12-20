A **Bloom filter** is a space-efficient probabilistic data structure that tells you whether an item is **definitely not** in a set or **possibly** in a set.

The key trade-off: it can give **false positives** (saying "maybe yes" when the answer is no), but **never false negatives** (it never says "no" for something that was added). In exchange, it uses far less memory than storing the items themselves.

## How it works

A Bloom filter has two parts:

1. A **bit array** of size *m*, all bits starting at 0.
2. **k different hash functions**, each mapping an item to a position in the array.

**Adding an item:** Run it through all *k* hash functions and set each resulting bit to 1.

**Checking an item:** Run it through the same *k* hash functions and look at those bits.

- If **any** bit is 0, the item was **definitely never added**.
- If **all** bits are 1, the item was **probably added**. Those bits might have been set by other items, which is where false positives come from.

### Small example

Bit array of size 10, with 3 hash functions:

- Add `"cat"` → hashes to 1, 4, 7 → set those bits.
- Add `"dog"` → hashes to 2, 4, 9 → set those bits.
- Check `"fish"` → hashes to 1, 3, 7 → bit 3 is 0 → **definitely not present**.
- Check `"bird"` → hashes to 1, 2, 9 → all are 1 → **"maybe present"**, a false positive, since those bits were set by `cat` and `dog`.

## Key properties

- **Very compact:** Roughly 10 bits per item gives about a 1% false-positive rate, regardless of how large the items are.
- **Fast:** Adding and checking are both O(k), essentially constant time.
- **Tunable:** You choose *m* and *k* based on the expected number of items and the false-positive rate you can accept.
- **No deletion** in the standard version, since clearing a bit could affect other items. (A **counting Bloom filter** supports deletion by using small counters instead of bits.)
- **Can't list contents:** You can only test membership, not retrieve the items.
- **Degrades as it fills:** Adding more items than planned raises the false-positive rate.

## When to use one

Use a Bloom filter when:

- You need to check membership in a **large set**.
- **Memory is limited**, or the real lookup is **expensive** (disk, network, database).
- An occasional false positive is acceptable because you can double-check it, but a false negative isn't.

The typical pattern is a **cheap pre-filter in front of an expensive lookup**: if the Bloom filter says "no," you skip the expensive check entirely.

### Real-world examples

- **Databases and storage engines** (Cassandra, HBase, RocksDB, LevelDB): before reading a file on disk, check its Bloom filter to see whether the key could be there. This avoids many unnecessary disk reads.
- **Web browsers:** Chrome once used one to check URLs against a list of known malicious sites locally, only querying the server on a "maybe."
- **Caches and CDNs:** Avoid caching "one-hit wonders" by only caching items that have been requested before.
- **Web crawlers:** Track which URLs have already been visited.
- **Recommendation systems:** Avoid showing users articles they've already seen (Medium has used this).
- **Distributed systems:** Reduce network traffic by checking whether a remote node might have data before asking for it.

## When not to use one

- When **false positives are unacceptable** and you can't verify them.
- When you need to **delete items**, **list items**, or **retrieve associated values**.
- When the set is **small** enough that a normal hash set fits comfortably in memory.

If you need deletion support or better space efficiency, alternatives worth looking at include **counting Bloom filters**, **cuckoo filters**, and **xor filters**.
