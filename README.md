# TypeLearn ⌨️

TypeLearn is an interactive, web-based learning application designed to improve typing speed, spelling accuracy, and programming vocabulary. Tailored for learners at all levels—from school students to university grads—TypeLearn combines gamified practice with seamless database integration.

---

## 🚀 Key Features

* **Beautiful Glassmorphic UI**: Sleek modern design featuring smooth gradient animations, dynamic hover states, and responsive glassmorphism.
* **Smart Onboarding**: Dynamic personalization that adapts content according to the user's category (School, Intermediate, Degree, BTech).
* **Two Specialized Learning Modules**:
  1. **Spelling Practice 📝**: Improve typing speed and spelling muscle memory across Easy, Medium, and Hard difficulty tiers with an active countdown timer.
  2. **Programming Vocabulary 💻**: Master technical terminology and coding concepts via a time-pressured MCQ system.
* **Session Reports 📊**: Real-time evaluation of typing speed, accuracy metrics, and an overall performance rating.
* **Supabase Integration ☁️**: Built-in backend connectivity for storing user profiles, customized question banks, and session scores.

---

## 🛠️ Tech Stack

* **Frontend**: Vanilla HTML5, CSS3, & Modern JavaScript (ES6+)
* **Database & Auth**: [Supabase](https://supabase.com/)
* **Typography**: Outfit / Inter Google Fonts
* **Theme**: Cyberpunk-inspired dark coder aesthetics

---

## 📂 Project Structure

```text
├── index.html        # Main application layout and screens
├── style.css         # Styling system, variables, and animations
├── js/
│   ├── app.js        # Main navigation and app entry point
│   ├── database.js   # Supabase client initialization & session state
│   ├── modules.js    # Interactive game loops (Spelling & MCQ)
│   └── user.js       # User details management and stats persistence
├── data_scripts/     # Datasets and Python generation tools
└── seed_supabase.py  # Seeding scripts for Supabase integration
```

---

## ⚡ Quick Start

1. Clone this repository to your local machine:
   ```bash
   git clone https://github.com/shaikhafijulrehaman-ops/Typelearn.git
   ```
2. Open `index.html` directly in any modern browser, or start a local development server:
   ```bash
   python -m http.server 8000
   ```
3. Open `http://localhost:8000` in your web browser.
