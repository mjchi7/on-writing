A hash function is a calculation that takes any input, such as a word or a whole file, and produces a short output of fixed length. Login systems store the hash of each password because they can check a password with the hash, and a person who steals the hashes cannot easily turn them back into the passwords.

## What a hash function does

A hash function reads the input and produces a string of characters called the hash. For example, the hash function SHA-256 always produces 64 hexadecimal characters (the digits 0 to 9 and the letters a to f), whatever the length of the input:

```
SHA-256("hello")  = 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
SHA-256("hello!") = a completely different 64-character string
```

A hash function used for security has these properties:

- The same input always gives the same hash.
- A small change in the input, such as one extra character, gives a hash with no visible relation to the first one.
- Nobody knows a practical method to calculate the input from the hash. The only general method is to guess inputs, hash each guess, and compare.
- It is practically impossible to find two different inputs that give the same hash.

A hash differs from encryption. Encryption changes data so that a person with the correct key can change it back. A hash has no key, and the calculation cannot be run backward.

## How a login system uses hashes

1. When you create an account, the system calculates the hash of your password.
2. The system stores the hash in its database and discards the password.
3. When you log in, the system calculates the hash of the password that you typed.
4. The system compares the new hash with the stored hash. If the two hashes are the same, the password is correct.

The system never needs to keep your real password, because the same password always gives the same hash.

## Why this protects users

Attackers sometimes copy a company's whole user database. If the database holds passwords in plain text, the attacker can log in as every user at once. Many people reuse a password on several sites, so the attacker can also try each password on email and bank accounts.

If the database holds only hashes, the attacker must guess each password and test each guess. Also, employees with access to the database cannot read users' passwords.

## Extra protections that real systems need

A plain hash is not enough, for two reasons.

The first reason is that people choose predictable passwords. An attacker can calculate the hashes of millions of common passwords once and store them in a table. After that, the attacker can look up each stolen hash in the table. To stop this, the system adds a salt before it hashes. A salt is a random value, different for each user, that the system stores next to the hash. Because each user has a different salt, two users with the password "summer2024" get different hashes. As a result, the attacker cannot use a precomputed table and must attack each account separately.

The second reason is speed. SHA-256 is designed to be fast, and one modern graphics card can calculate billions of SHA-256 hashes per second. At that rate, an attacker can test every short password quickly. For this reason, login systems use password hashing functions that are slow on purpose, such as bcrypt, scrypt, or Argon2. You can configure these functions so that one hash takes, for example, a tenth of a second. That delay does not matter to a user who logs in once. But it reduces an attacker's guessing rate by a factor of millions.

Hashes do not protect weak passwords completely. If your password is "123456", an attacker will still find it among the first guesses. A long, unique password stays protected even when a site's database is stolen, as long as the site uses a salt and a slow hashing function.
