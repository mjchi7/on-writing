A large language model (LLM) writes an answer one small piece of text at a time. At each step, it calculates a probability for every possible next piece, picks one, adds it to the text, and repeats. It stops when it picks a special "end" piece or reaches a length limit. Everything else, such as following instructions or reasoning through a problem, comes from how well it has learned to choose the next piece.

## The pieces: tokens

The model does not work with letters or whole words. It works with tokens. A token is a common chunk of text, often a word or part of a word. For example, a tokenizer might split "unbelievable" into "un", "believ", and "able". A typical model has a vocabulary of about 50,000 to 200,000 different tokens. In English, one token is on average about three quarters of a word.

## One step of writing

Suppose the text so far is "The capital of France is". The model does these things:

1. It converts each token into a long list of numbers, called a vector.
2. It passes these vectors through many layers of calculations. Each layer lets each token's vector take in information from the earlier tokens. This mechanism is called attention. It is how the model connects "capital" and "France" to work out what comes next.
3. At the end, it produces a score for every token in its vocabulary. It converts the scores into probabilities that add up to 100%.

The result might look like this:

| Next token | Probability |
|---|---|
| " Paris" | 92% |
| " a" | 3% |
| " the" | 2% |
| all others | 3% |

4. The model picks a token from this list. If it always picks the most likely token, the output is predictable. Most chat systems instead pick at random according to the probabilities, sometimes adjusted by a setting called temperature. A lower temperature makes the likely tokens even more likely.
5. It adds " Paris" to the text and starts again from step 1 with the longer text.

A 500-word answer takes about 650 of these steps. Each step uses all the text so far, including your question and any system instructions.

## Where the knowledge comes from

The model's behavior is set by billions of numbers called parameters, or weights. These numbers are set during training, which has two main stages:

- Pretraining. The model reads a very large amount of text from books, websites, and code. For each position in the text, it predicts the next token, compares its prediction with the real token, and adjusts its weights slightly to reduce the error. It repeats this trillions of times. To predict text well, the model has to store facts, grammar, and common patterns of reasoning in its weights.
- Fine-tuning. Developers then train the model on examples of good conversations. They also use human ratings or automated checks to reward helpful, accurate answers. This stage turns a model that continues any text into a model that answers questions and follows instructions.

When the model writes an answer, it does not search a database of stored documents. It produces each token from its weights and the text in front of it. Some chat products add a separate search step and paste the results into the text before the model runs.

## What follows from this design

- The model can state false facts in confident language. It produces likely text, and a likely-sounding sentence can be wrong. People call this "hallucination."
- The same question can get different answers, because the model samples tokens at random.
- The model knows nothing after its training data ends, unless a tool or the user puts newer information into the text.
- The model can only use a limited amount of text at once, called the context window. Modern models can handle hundreds of thousands of tokens, but text beyond the limit is not seen.
- Writing out steps can improve answers to hard problems. Each written step becomes part of the text, so the model can use it when it chooses later tokens.
