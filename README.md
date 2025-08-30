Hangman Game (Python - Task 1)

A simple, text-based Hangman game built in Python for beginners. This version uses a predefined list of words and demonstrates the fundamentals of programming with basic console input and output.

---
 ✅ Task Overview

**Goal:**
Create a console-based Hangman game where the player guesses a hidden word, one letter at a time.

---

🧩 Features

* Uses a small list of 5 predefined words
* Maximum of **6 incorrect guesses**
* Text-only interface (no graphics or audio)
* Simple and beginner-friendly code

---

🧠 Key Concepts Used

* `random` module for word selection
* `while` loop for game progression
* `if-else` statements for game logic
* String and list manipulation for guesses and word display

---

📂 Project Structure

```
hangman-task1/
├── hangman.py        # Main Python script
└── README.md         # Project documentation
```

---
 🛠️ Requirements

* Python 3.x
* No external libraries required

---

 🚀 How to Run

1. Download or clone the repository:

```bash
git clone https://github.com/your-username/hangman-task1.git
cd hangman-task1
```

2. Run the Python script:

```bash
python hangman.py
```

---

🕹️ How to Play

* The game randomly selects one word from a list of 5.
* You have **6 attempts** to guess the correct word.
* Enter one letter per turn.
* If the guessed letter is in the word, it's revealed.
* If not, you lose a life.
* The game ends when:

  * You guess the full word (You win!)
  * You run out of guesses (Game over)

---

 💡 Example

```
Word: _ _ _ _ _
Guess a letter: e
Incorrect! You have 5 guesses left.

Word: _ e _ _ _
Guess a letter: t
Correct!
...
```
