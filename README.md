# 🏓 Ping Pong Game (Python Object oriented Programming)

This project is a fully functional **two-player Ping Pong (Pong) game** . 

---

## Overview

The game simulates the classic Pong experience, where two players control paddles on opposite sides of the screen and attempt to bounce the ball past their opponent. The implementation focuses on clean structure, modular design, and smooth gameplay mechanics.

---

## Key Features

* Two-player interactive gameplay
* Real-time ball movement with adjustable speed
* Accurate collision detection (paddles and walls)
* Dynamic score tracking system
* Automatic ball reset and direction switching after each point
* Custom window setup with icon and styling

---

## Technical Highlights

* Applied **Object-Oriented Programming (OOP)** by separating logic into dedicated classes:

  * `Paddle` for player controls
  * `Ball` for movement and physics
  * `ScoreBoard` for tracking and displaying scores

* Implemented a **game loop** using `screen.update()` and `time.sleep()` for smooth animation

* Designed **collision handling logic**:

  * Vertical wall bounce using coordinate checks
  * Paddle collision using distance-based detection

* Used **event listeners** to handle real-time keyboard input

---

## Controls

| Player       | Keys             |
| ------------ | ---------------- |
| Right Paddle | ↑ / ↓ Arrow Keys |
| Left Paddle  | W / S            |

---

## Technologies Used

* Python 3
* Turtle Graphics Module
* Tkinter (for window customization)

---

## Project Structure

```id="n3g6y1"
.
├── main.py
├── paddle.py
├── ball.py
├── scoreboard.py
├── icons8-ping-pong-48.png
```



---

## Future Improvements

* Add AI-controlled opponent
* Introduce sound effects and visual enhancements
* Implement difficulty levels
* Improve collision physics for more realistic gameplay

---

## Summary

This project demonstrates my ability to build an interactive application from scratch, organize code using object-oriented principles, and manage real-time user input and animation. It reflects a solid foundation in Python programming and problem-solving in a game development context.

---

Feel free to explore, fork, or contribute!
