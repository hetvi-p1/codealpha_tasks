Task 1: Hangman Game using Flask 🎮

📌 Objective

Develop a web-based Hangman game using Flask where users can guess letters and track their score.

---

🛠️ Technologies Used

- Python
- Flask (Web Framework)
- HTML (Templates)
- Session Management

---

💡 Features

- User login with name
- Random word selection
- Letter guessing system (A–Z buttons)
- Score tracking:
  - +2 for correct guess
  - -1 for wrong guess
- Maximum 6 wrong attempts
- Win/Lose conditions
- Sound effects (win/lose)
- Leaderboard system (stored in file)

---



▶️ How to Run

1. Install Flask:

pip install flask

2. Run the application:

python app.py

3. Open browser and go to:

http://127.0.0.1:5000/

---

🧪 How It Works

- User enters name to start the game
- A random word is selected
- User clicks letters to guess the word
- Score updates based on correct/wrong guesses
- Game ends when:
  - All letters guessed (Win 🎉)
  - 6 wrong attempts reached (Lose 💀)
- Score is saved in "leaderboard.txt"

---

📖 Concepts Used

- Flask Routing
- HTML Templates (Jinja2)
- Sessions in Flask
- File Handling
- Conditional Logic

---

✅ Conclusion

This project demonstrates how to build an interactive web application using Flask. It combines backend logic with frontend UI and introduces session handling and file-based data storage.

---

