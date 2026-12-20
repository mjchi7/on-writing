## What a hash function is

A **hash function** takes some input (text, a file, anything) and turns it into a fixed-length string of characters, called a *hash* or *digest*. For example, with SHA-256:

```
"hello"  → 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
"hello!" → ce06092fb948d9ffac7d1a376e404b26b7575bcc11ee05a4615fef4fec3a308b
```

A cryptographic hash function has a few key properties:

- **Deterministic:** The same input always gives the same output.
- **One-way:** Given the hash, there's no practical way to work backward to the original input.
- **Avalanche effect:** A tiny change in the input (adding one "!") produces a completely different output.
- **Collision-resistant:** It's extremely hard to find two different inputs that produce the same hash.

## Why login systems store hashes instead of passwords

The core idea: **the server doesn't need to know your password; it only needs to check that you know it.**

Here's how it works:

1. **When you sign up**, the server hashes your password and stores only the hash.
2. **When you log in**, the server hashes whatever you typed and compares it to the stored hash.
3. If they match, you typed the right password. Because hashing is deterministic, the right password always produces the same hash.

The payoff comes when something goes wrong:

- **Database breaches.** If attackers steal the user table, they get a pile of hashes, not passwords. Since hashes are one-way, they can't simply read off everyone's password.
- **Password reuse.** Many people reuse passwords across sites. If a site stored plaintext passwords, one breach would unlock users' email, bank, and other accounts too.
- **Insider risk.** Employees with database access can't see users' passwords either.

## Important details real systems add

A plain hash alone isn't enough, because attackers have tricks:

- **Salting.** Attackers use precomputed tables of hashes for common passwords ("rainbow tables"). To defeat this, systems add a random value called a *salt* to each password before hashing, and store the salt alongside the hash. Two users with the password `password123` end up with totally different hashes, and precomputed tables become useless.

- **Slow hash functions.** General-purpose hashes like SHA-256 are designed to be *fast*, which is bad here: an attacker with a GPU can try billions of guesses per second. Password storage uses deliberately slow, tunable algorithms like **bcrypt**, **scrypt**, or **Argon2**. Taking ~100 ms per check is unnoticeable for a single login but makes brute-forcing millions of guesses enormously expensive.

## Summary

A hash function is a one-way fingerprint for data. Login systems store salted, slow hashes of passwords so they can verify logins without ever keeping the actual passwords, which means a stolen database doesn't directly hand attackers everyone's credentials.
