# 🏆 Find Perfect Sport

**Find Perfect Sport** – An AI-powered quiz that analyzes personality traits and physical preferences to recommend the most suitable sport using a scoring-based recommendation engine.

## 🌐 Live Demo

🔗 **[Try it here](https://sportmatch-tan.vercel.app)**

![Vercel Deploy](https://img.shields.io/badge/Deployed%20on-Vercel-black?style=for-the-badge&logo=vercel)

## ✨ Features

- **AI-Powered Scoring Engine** — Each answer contributes weighted points to 18 sports across multiple dimensions (stamina, strategy, teamwork, precision, physicality, adaptability)
- **15 Personality Questions** — Carefully selected questions that map your traits to the best-fit sport
- **18 Sports Covered** — Football, Basketball, Cricket, Tennis, Badminton, Swimming, Running, Cycling, Volleyball, Table Tennis, Chess, Boxing, Golf, Hockey, Gymnastics, Archery, Skiing, Surfing
- **AI Confidence Score** — Real match percentage calculated against each sport's theoretical maximum
- **Dimension Breakdown** — Visual bars showing your profile across 6 personality dimensions
- **Top 5 Recommendations** — Progress bars with match percentages for your top sport matches
- **Dynamic AI Explanation** — Unique paragraph generated from your specific answer combination
- **Profile Trait Tags** — Auto-generated personality pills based on your responses
- **Beautiful Dark Theme** — Animated floating icons, glowing orbs, confetti celebration
- **Fully Responsive** — Works seamlessly on mobile and desktop

## 🛠️ Tech Stack

- **HTML5 / CSS3 / JavaScript** — Single-file architecture, zero dependencies
- **CSS Animations** — Floating icons, shimmer effects, slide transitions, confetti canvas
- **Web Audio API** — Click and success sound effects
- **Canvas API** — Confetti celebration on results
- **Vercel** — Static deployment
- **Replit** — Python runtime with `.replit` runner

## 🚀 Run Locally

```bash
# Using Python
python server.py

# Custom port
python server.py 8080
```

Then open `http://localhost:3000` in your browser.

## Deploy

### Vercel

- Keep `vercel.json` in the project root.
- Deploy as a static site (it serves `index.html` for all routes).

### Replit

- Import this repository into Replit.
- Replit uses `.replit` and runs `python server.py` automatically.
- `server.py` supports Replit's `PORT` environment variable.

## 📁 Project Structure

```
├── index.html        # Complete single-file web application
├── server.py         # Python static file server
├── .replit           # Replit run/deployment config
├── vercel.json       # Vercel deployment configuration
├── start_server.bat  # Windows quick-start launcher
└── README.md         # Project documentation
```

## 📄 License

MIT License
