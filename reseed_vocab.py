import psycopg2
from psycopg2.extras import execute_batch
import json

programmingQuestions = {
  "school": {
    "easy": [
      {"question": "Multiplication operator in Python?", "options": ["*", "+", "%"], "correctAnswer": "*", "language": "Python"},
      {"question": "Addition operator?", "options": ["+", "-", "*"], "correctAnswer": "+", "language": "C"},
      {"question": "Division operator?", "options": ["/", "%", "+"], "correctAnswer": "/", "language": "Java"},
      {"question": "Modulus operator?", "options": ["%", "/", "*"], "correctAnswer": "%", "language": "C"},
      {"question": "Java null keyword?", "options": ["null", "NULL", "None"], "correctAnswer": "null", "language": "Java"},
      {"question": "Python print function?", "options": ["print()", "echo()", "show()"], "correctAnswer": "print()", "language": "Python"},
      {"question": "Increment operator?", "options": ["++", "--", "=="], "correctAnswer": "++", "language": "C"},
      {"question": "Equality operator?", "options": ["==", "=", "!="], "correctAnswer": "==", "language": "Java"},
      {"question": "Less than operator?", "options": ["<", ">", "<="], "correctAnswer": "<", "language": "Python"},
      {"question": "Greater than operator?", "options": [">", "<", ">="], "correctAnswer": ">", "language": "C"}
    ],
    "medium": [
      {"question": "Logical AND operator?", "options": ["&&", "||", "&"], "correctAnswer": "&&", "language": "Java"},
      {"question": "Logical OR operator?", "options": ["||", "&&", "|"], "correctAnswer": "||", "language": "C"},
      {"question": "Loop keyword in Python?", "options": ["for", "loop", "repeat"], "correctAnswer": "for", "language": "Python"},
      {"question": "Conditional keyword?", "options": ["if", "when", "check"], "correctAnswer": "if", "language": "Java"},
      {"question": "Function keyword in Python?", "options": ["def", "func", "function"], "correctAnswer": "def", "language": "Python"}
    ],
    "hard": [
      {"question": "Exception handling keyword?", "options": ["try", "error", "handle"], "correctAnswer": "try", "language": "Java"},
      {"question": "Stop loop keyword?", "options": ["break", "stop", "exit"], "correctAnswer": "break", "language": "Python"},
      {"question": "Skip loop iteration?", "options": ["continue", "skip", "pass"], "correctAnswer": "continue", "language": "C"}
    ]
  },
  "btech": {
    "medium": [
      {"question": "Which data structure uses FIFO?", "options": ["Queue", "Stack", "Tree"], "correctAnswer": "Queue", "language": "DSA"},
      {"question": "Which keyword creates object in Java?", "options": ["new", "create", "class"], "correctAnswer": "new", "language": "Java"}
    ],
    "hard": [
      {"question": "OSI model has how many layers?", "options": ["7", "5", "9"], "correctAnswer": "7", "language": "Networking"},
      {"question": "Which algorithm uses divide and conquer?", "options": ["Merge Sort", "Bubble Sort", "Linear Search"], "correctAnswer": "Merge Sort", "language": "DSA"},
      {"question": "Brain of computer?", "options": ["CPU", "RAM", "SSD"], "correctAnswer": "CPU", "language": "Computer Architecture"}
    ]
  }
}

conn = psycopg2.connect(
    host="db.psxlzjsqtrdtdjudwhrx.supabase.co",
    port=5432,
    user="postgres",
    password="Typelearn@1908",
    database="postgres"
)
cur = conn.cursor()
try:
    cur.execute("ALTER TABLE vocab_questions ADD COLUMN options JSONB;")
except psycopg2.errors.DuplicateColumn:
    conn.rollback() # column exists
    
cur.execute("DELETE FROM vocab_questions;")
conn.commit()

vocab_data = []
for cat, levels in programmingQuestions.items():
    for lvl, questions in levels.items():
        for q in questions:
            vocab_data.append((cat, lvl, q['question'], q['correctAnswer'], json.dumps(q['options'])))

execute_batch(cur, "INSERT INTO vocab_questions (category, level, question, answer, options) VALUES (%s, %s, %s, %s, %s);", vocab_data, page_size=500)
conn.commit()
cur.close()
conn.close()
print("Reseeded vocab_questions with options!")
