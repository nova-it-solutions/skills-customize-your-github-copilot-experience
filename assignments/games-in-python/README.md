
# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a complete Hangman word-guessing game using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Word and Game State

#### Description
Create a predefined list of words and initialize the variables needed to track the hidden word, guessed letters, and remaining incorrect attempts.

#### Requirements
Completed program should:

- Store at least 10 words in a list.
- Randomly select one word from the list.
- Display the hidden word with an underscore for each unguessed letter.
- Track guessed letters and the number of incorrect guesses remaining.

### 🛠️ Implement Letter Guessing

#### Description
Use a loop to repeatedly ask the player for a letter and update the game state based on the guess.

#### Requirements
Completed program should:

- Accept one letter at a time using `input()`.
- Check whether the guess appears in the hidden word.
- Reveal each matching letter in the progress display, for example: `_ a _ _ _`
- Track incorrect guesses and reduce the remaining attempts for a guess that is not in the word.
- Inform the player whether each guess is correct or incorrect.
- Prevent already guessed letters from affecting the remaining attempts.

### 🛠️ Finish and Test the Game

#### Description
Add clear win and lose conditions, then test the game using different guesses to verify that it works correctly.

#### Requirements
Completed program should:

- End when the player reveals every letter in the word.
- End when the player runs out of incorrect attempts.
- Display a win message and the completed word when the player wins.
- Display a lose message and reveal the hidden word when the player loses.
- Include at least one example of a completed game round in a code block.
  ```text
  Hidden word: _ _ _ _ _ _
  Enter a letter: p
  p _ _ _ _ _
  Enter a letter: y
  p y _ _ _ _
  Enter a letter: t
  p y t _ _ _
  Enter a letter: h
  p y t h _ _
  Enter a letter: o
  p y t h o _
  Enter a letter: n
  You win! The word was python.
  ```
