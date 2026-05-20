import psycopg2
from psycopg2.extras import execute_batch
import json
import time

typingQuestions = {
    "intermediate": {
        "easy": ["variable", "constant", "integer", "float", "boolean", "string", "array", "object", "function", "method"],
        "medium": ["iteration", "selection", "parameter", "argument", "compile", "execute", "syntax", "semantics", "logic", "debug"],
        "hard": ["recursion", "polymorphism", "encapsulation", "inheritance", "asynchronous", "synchronous", "concurrency", "parallelism"]
    },
    "degree": {
        "easy": ["frontend", "backend", "fullstack", "database", "server", "client", "network", "protocol", "domain", "hosting"],
        "medium": ["middleware", "framework", "library", "repository", "version", "control", "branch", "merge", "commit", "push"],
        "hard": ["microservices", "kubernetes", "docker", "container", "orchestration", "deployment", "continuous", "integration", "delivery"]
    }
}

programmingQuestions = {
    "intermediate": {
        "easy": [
            {"question": "What does HTML stand for?", "options": ["Hyper Text Markup Language", "Hyperlinks and Text Markup Language", "Home Tool Markup Language"], "correctAnswer": "Hyper Text Markup Language"},
            {"question": "What does CSS stand for?", "options": ["Cascading Style Sheets", "Computer Style Sheets", "Creative Style Sheets"], "correctAnswer": "Cascading Style Sheets"},
            {"question": "Which symbol is used for comments in JS?", "options": ["//", "<!--", "#"], "correctAnswer": "//"}
        ],
        "hard": [
            {"question": "What is recursion?", "options": ["A function calling itself", "A type of loop", "A data structure"], "correctAnswer": "A function calling itself"},
            {"question": "Which sorting algorithm is fastest on average?", "options": ["Quick Sort", "Bubble Sort", "Insertion Sort"], "correctAnswer": "Quick Sort"},
            {"question": "What is a closure?", "options": ["A function with preserved data", "A closed loop", "A compiler error"], "correctAnswer": "A function with preserved data"}
        ]
    },
    "degree": {
        "medium": [
            {"question": "Which SQL command is used to add new data?", "options": ["INSERT", "ADD", "UPDATE"], "correctAnswer": "INSERT"},
            {"question": "What is the main advantage of REST APIs?", "options": ["Statelessness", "Stateful", "Uses SOAP"], "correctAnswer": "Statelessness"},
            {"question": "Which HTTP method is used to update data?", "options": ["PUT", "GET", "DELETE"], "correctAnswer": "PUT"}
        ],
        "hard": [
            {"question": "What is Docker primarily used for?", "options": ["Containerization", "Virtual Machines", "Database Storage"], "correctAnswer": "Containerization"},
            {"question": "What does CI/CD stand for?", "options": ["Continuous Integration/Continuous Deployment", "Code Integration/Code Delivery", "Compiled Instructions/Compiled Data"], "correctAnswer": "Continuous Integration/Continuous Deployment"}
        ]
    }
}

for _ in range(3):
    try:
        conn = psycopg2.connect(
            host="db.psxlzjsqtrdtdjudwhrx.supabase.co",
            port=5432,
            user="postgres",
            password="Typelearn@1908",
            database="postgres",
            connect_timeout=10
        )
        cur = conn.cursor()

        spelling_data = []
        for cat, levels in typingQuestions.items():
            for lvl, words in levels.items():
                for w in words:
                    spelling_data.append((cat, lvl, w))

        execute_batch(cur, "INSERT INTO spelling_questions (category, level, word) VALUES (%s, %s, %s);", spelling_data, page_size=500)

        vocab_data = []
        for cat, levels in programmingQuestions.items():
            for lvl, questions in levels.items():
                for q in questions:
                    vocab_data.append((cat, lvl, q['question'], q['correctAnswer'], json.dumps(q['options'])))

        execute_batch(cur, "INSERT INTO vocab_questions (category, level, question, answer, options) VALUES (%s, %s, %s, %s, %s);", vocab_data, page_size=500)

        conn.commit()
        cur.close()
        conn.close()
        print(f"Successfully appended {len(spelling_data)} new spelling words and {len(vocab_data)} new vocab questions to the database!")
        break
    except Exception as e:
        print(f"Error: {e}. Retrying in 5 seconds...")
        time.sleep(5)
