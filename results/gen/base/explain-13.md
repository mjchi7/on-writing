At its core, a large language model writes an answer **one small piece at a time, repeatedly predicting what comes next**. But there's a lot going on inside each of those predictions.

## 1. Text is broken into tokens

The model doesn't see letters or whole words directly. Your prompt is split into **tokens**: chunks that are often a word, part of a word, or punctuation. "Unbelievable!" might become something like `Un`, `believ`, `able`, `!`. Each token is mapped to a list of numbers (a vector) that the model can do math on.

## 2. The model predicts the next token

Given all the tokens so far (your question plus anything it has already written), the model computes a **probability for every possible next token** in its vocabulary, often 100,000 or more options.

For example, after "The capital of France is", it might assign very high probability to `Paris` and tiny probabilities to everything else.

## 3. It picks one, adds it, and repeats

A token is chosen from that probability distribution, appended to the text, and the whole process runs again with the new, slightly longer text. This loop continues until the model produces a special "end" token or hits a length limit.

So a 500-word answer involves several hundred separate passes through the model, each one producing just one token.

How the token is chosen matters:
- Always picking the most likely token makes output predictable but can be repetitive.
- Sampling with some randomness (controlled by a setting called **temperature**) makes output more varied. That's why you can get different answers to the same question.

## 4. What happens inside each prediction

The model is a **neural network**, specifically a *transformer*, with billions of numerical parameters. Each prediction passes the token vectors through many layers. The key mechanism is **attention**: at each layer, every token can "look at" every earlier token and pull in relevant information.

This is how the model handles context. When predicting the next word in "The trophy didn't fit in the suitcase because **it** was too big," attention helps the model connect "it" to "trophy." Across dozens of layers, the representations build up from surface features toward more abstract ones: syntax, meaning, facts, the structure of the argument being made.

## 5. Where the knowledge comes from

The parameters were set during **training**:

- **Pretraining:** The model read an enormous amount of text and was trained, over and over, to predict the next token. Getting good at that forces it to absorb grammar, facts, reasoning patterns, coding conventions, and much more, because all of that helps predict what comes next.
- **Fine-tuning:** The model is then further trained, often with human feedback, to behave like a helpful assistant: follow instructions, answer questions clearly, decline harmful requests, and so on.

The model has no database it looks things up in (unless it's been given a tool like web search). Its "knowledge" is encoded implicitly in those billions of parameters.

## 6. What this means in practice

- **It doesn't plan the whole answer upfront in words**, but its internal representations do carry information about where the text is going, which is why answers can be coherent and well-structured.
- **It can be confidently wrong.** The model produces what's plausible given its training, which is usually but not always what's true. That's where "hallucinations" come from.
- **Context is everything.** The model only "knows" about your conversation because the whole conversation is fed back in as input every time. It has no memory beyond that (unless a separate memory system is added).
- **Showing its reasoning can help.** Because each token builds on the previous ones, writing out intermediate steps gives the model more to work with, which often improves accuracy on hard problems.

## In one sentence

A large language model turns your text into numbers, runs them through a huge trained network to predict the most fitting next token, adds that token, and repeats, hundreds of times, until a full answer has been written.
