A hash function is a function that takes any input, such as a password, and produces a fixed-length string of characters. The same input always produces the same output. Login systems store this output instead of the password, so a stolen database does not directly reveal anyone's password.

## What a hash function does

For example, the SHA-256 hash function turns the text `hunter2` into this 64-character string:

```
f52fbd32b2b3b86ff88ef6c490628285f482af15ddcb29541f94bcf526a3f6c7
```

A hash function used for security has these properties:

- The output always has the same length, whether the input is 1 character or 1 million characters.
- The same input always gives the same output.
- A small change in the input gives a completely different output. The hash of `hunter3` has no visible similarity to the hash of `hunter2`.
- Nobody knows a practical way to compute the input from the output. The only general method is to guess inputs, hash each guess, and compare the results.

## How a login system uses hashes

1. When you create an account, the server hashes your password and stores only the hash.
2. When you log in, the server hashes the password that you type.
3. The server compares the new hash with the stored hash. If the two hashes match, the password is correct.

The server never needs to store the password itself, because it only has to check that the typed password produces the same hash.

## Why this protects users

Attackers sometimes steal a copy of a user database. If the database holds plain passwords, the attacker can log in as every user at once. Many people reuse the same password on other sites, so the attacker can also try those passwords on email and bank accounts.

If the database holds only hashes, the attacker must guess each password and hash every guess. A strong, unique password can take years to find this way. Attackers still find weak passwords quickly, so hashing reduces the damage but does not remove it.

## Two details that real systems add

A fast hash function such as SHA-256 is a poor choice for passwords. A modern graphics card can compute billions of SHA-256 hashes per second, so an attacker can test a large list of common passwords in seconds. Password systems therefore use slow hash functions that are designed for this job, such as bcrypt, scrypt, or Argon2. These functions take a configurable amount of time and memory for each hash, for example 100 milliseconds. That delay is small for one login, but it makes billions of guesses very expensive.

Systems also add a salt to each password. A salt is a random value that the server generates for each user and stores next to the hash. The server hashes the salt and the password together. Two users with the same password then get different hashes. As a result, an attacker cannot use a precomputed table of hashes for common passwords, and must attack each account separately.

A stored record for one user might look like this (bcrypt format, which holds the cost setting, the salt, and the hash in one string):

```
$2b$12$R9h/cIPz0gi.URNNX3kh2OPST9/PgBkqquzi.Ss7KIUgO2t0jWMUW
```

Here `12` is the cost setting. Each increase of 1 doubles the time that one hash takes.
