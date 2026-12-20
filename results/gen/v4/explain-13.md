A large language model (LLM) writes an answer one small piece of text at a time. At each step, it calculates how likely each possible next piece is, given all the text so far. Then it picks one piece, adds it to the text, and repeats the calculation. It stops when it picks a special "end" piece or reaches a length limit.

## Tokens

The small pieces of text are called tokens. A token is often a whole common word, part of a longer word, a number, or a punctuation mark. For example, a model might split "unbelievable!" into "un", "believ", "able", and "!". A typical model has a fixed list of about 50,000 to 200,000 different tokens. In English, one token is about three quarters of a word on average.

## What happens at each step

1. The model receives the text so far as a list of tokens. This text includes your question, any instructions from the app, earlier messages in the chat, and the part of the answer that the model has already written.
2. The model runs this list through a neural network. A neural network is a long chain of calculations with billions of numbers, called parameters, that were set during training.
3. The output is a score for every token in its list. The model turns the scores into probabilities that add up to 100%.
4. The software picks one token based on these probabilities. It usually picks a likely token, but it sometimes picks a less likely one. A setting called temperature controls how often it picks the less likely tokens. For this reason, the same question can get different answers.
5. The software adds the chosen token to the text and goes back to step 1.

For example, after the text "The capital of France is", the model might give " Paris" a probability of 95% and other tokens small probabilities. The software almost always picks " Paris". Then the model calculates the next token after "The capital of France is Paris", which might be "." with high probability.

A long answer requires hundreds or thousands of these steps. The model does not write a full plan of the answer first and then fill it in. Each token depends only on the tokens before it. However, the calculation at each step can take the whole earlier text into account. As a result, the answer usually stays consistent across paragraphs.

## How the model gets its parameters

Training happens before you use the model, in two main stages.

In pretraining, the model reads a very large amount of text, such as books, websites, and code. At each position, it predicts the next token, and the training program compares the prediction with the real next token. Then the program adjusts the parameters a little so that the correct token gets a higher probability next time. After trillions of these adjustments, the model predicts text well. To predict text well, the model must capture a lot about grammar, facts, and reasoning patterns that appear in the text.

In fine-tuning, developers train the model further on examples of good answers to questions. They also use ratings from people who compare two answers and choose the better one. This stage makes the model answer questions helpfully and follow instructions, instead of only continuing text.

## Consequences for you as a user

- The model does not look up facts in a database while it writes, unless the app gives it a tool such as web search. It produces text that matches the patterns from training. This is why a model can state a wrong fact or an invented source with confidence. People call these errors "hallucinations".
- The model's knowledge stops at the date when the training data was collected.
- The model can use only the text that fits in its context window. The context window is the maximum number of tokens that the model can take as input at one time. In a very long chat, the app may drop or shorten the oldest messages.
- Clear and specific questions give better answers, because your words are part of the text that the model uses to calculate every next token.
