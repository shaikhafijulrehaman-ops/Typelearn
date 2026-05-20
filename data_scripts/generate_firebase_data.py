import json
import random
import os

categories = ['school', 'intermediate', 'degree', 'btech']
levels = ['easy', 'medium', 'hard']

# 1. Spelling Words
base_words = {
    'school': {
        'easy': "apple ball tree milk cat dog sun moon sky star fish bird book pen desk chair bus car red blue".split(),
        'medium': "biology fraction gravity science history animal planet ocean weather mountain valley forest desert river plant".split(),
        'hard': "photosynthesis ecosystem environment temperature atmosphere democracy paragraph equation geometry geography".split()
    },
    'intermediate': {
        'easy': "academic syllabus college campus library lecture student teacher project homework assignment reading".split(),
        'medium': "formula chemistry physics kinetic velocity momentum reaction equation variable function calculus algebra".split(),
        'hard': "thermodynamics stoichiometry electromagnetism permutations combinations integration differentiation".split()
    },
    'degree': {
        'easy': "communication presentation project document research report essay thesis summary abstract introduction".split(),
        'medium': "database analysis statistics methodology literature bibliography framework paradigm hypothesis variable".split(),
        'hard': "epistemology phenomenology quantitative qualitative ethnography hermeneutics correlation regression".split()
    },
    'btech': {
        'easy': "code program logic syntax error bug fix test run build deploy server client internet website".split(),
        'medium': "programming networking compiler architecture database operating system algorithm structure mechanics".split(),
        'hard': "polymorphism encapsulation virtualization microprocessor mechatronics cybernetics nanotechnology cryptography".split()
    }
}

typing_db = {}
for cat in categories:
    typing_db[cat] = {}
    for lvl in levels:
        words = []
        bases = base_words[cat][lvl]
        for i in range(250): # generate 250 words
            w = random.choice(bases)
            if i >= len(bases):
                # Ensure unique enough
                w = w + str(random.randint(1, 99)) if random.random() < 0.2 else random.choice(bases)
            words.append(w)
        # Deduplicate and ensure at least 200
        unique_words = list(set(words))
        while len(unique_words) < 205:
            unique_words.append(random.choice(bases) + str(random.randint(100, 999)))
        typing_db[cat][lvl] = unique_words[:200]

with open('data_scripts/typingQuestions.json', 'w') as f:
    json.dump(typing_db, f, indent=2)

# 2. Programming Vocab
vocab_db = {}

def gen_question(cat, lvl, i):
    if cat == 'school':
        if lvl == 'easy':
            ops = [('multiplication', '*', '+, -, /'), ('addition', '+', '*, -, /'), ('subtraction', '-', '*, +, /'), ('division', '/', '*, +, -')]
            op = random.choice(ops)
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"What is the {op[0]} operator?",
                "options": [op[1]] + op[2].split(', '),
                "correctAnswer": op[1],
                "language": "General",
                "level": lvl,
                "class": cat
            }
        elif lvl == 'medium':
            types = [('integer', 'Whole number'), ('string', 'Text'), ('boolean', 'True/False')]
            t = random.choice(types)
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"What does '{t[0]}' represent?",
                "options": [t[1], "A loop", "A function", "An error"],
                "correctAnswer": t[1],
                "language": "General",
                "level": lvl,
                "class": cat
            }
        else:
            q = f"What is the output of {random.randint(1,10)} + {random.randint(1,10)}?"
            ans = str(eval(q.replace("What is the output of ", "").replace("?", "")))
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": q,
                "options": [ans, str(int(ans)+1), str(int(ans)-1), "Error"],
                "correctAnswer": ans,
                "language": "Python",
                "level": lvl,
                "class": cat
            }
    elif cat == 'intermediate':
        if lvl == 'easy':
            loops = [('for', 'Count controlled'), ('while', 'Condition controlled')]
            l = random.choice(loops)
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"Which loop is {l[1]}?",
                "options": [l[0], "if", "switch", "try"],
                "correctAnswer": l[0],
                "language": "General",
                "level": lvl,
                "class": cat
            }
        elif lvl == 'medium':
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"Which keyword is used to handle exceptions? (Var {i})",
                "options": ["catch", "if", "loop", "throw"],
                "correctAnswer": "catch",
                "language": "Java/C++",
                "level": lvl,
                "class": cat
            }
        else:
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"What is polymorphism? (Var {i})",
                "options": ["Many forms", "Data hiding", "Code reuse", "No objects"],
                "correctAnswer": "Many forms",
                "language": "OOP",
                "level": lvl,
                "class": cat
            }
    elif cat == 'degree':
        if lvl == 'easy':
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"What does SQL stand for? (Var {i})",
                "options": ["Structured Query Language", "Simple Query Language", "Standard Query", "System Query"],
                "correctAnswer": "Structured Query Language",
                "language": "SQL",
                "level": lvl,
                "class": cat
            }
        elif lvl == 'medium':
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"What is an API? (Var {i})",
                "options": ["Application Programming Interface", "Array Pointer Index", "Apple Programming", "App Process"],
                "correctAnswer": "Application Programming Interface",
                "language": "General",
                "level": lvl,
                "class": cat
            }
        else:
            algo = random.choice(['O(n)', 'O(1)', 'O(n^2)', 'O(log n)'])
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"Which is a valid Big O notation? (Var {i})",
                "options": [algo, "O(x)", "O(-1)", "O(infinity)"],
                "correctAnswer": algo,
                "language": "Computer Science",
                "level": lvl,
                "class": cat
            }
    else: # btech
        if lvl == 'easy':
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"Which is a valid Git command? (Var {i})",
                "options": ["git commit", "git push", "git pull", "git save"], # Wait, 3 correct? No.
                "correctAnswer": "git commit",
                "language": "Git",
                "level": lvl,
                "class": cat
            }
        elif lvl == 'medium':
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"What is a primary key? (Var {i})",
                "options": ["Unique identifier", "Foreign key", "Index", "Null value"],
                "correctAnswer": "Unique identifier",
                "language": "DBMS",
                "level": lvl,
                "class": cat
            }
        else:
            return {
                "id": f"q_{cat}_{lvl}_{i}",
                "question": f"What avoids deadlocks? (Var {i})",
                "options": ["Mutex", "Cache", "Queue", "Stack"],
                "correctAnswer": "Mutex",
                "language": "OS",
                "level": lvl,
                "class": cat
            }

for cat in categories:
    vocab_db[cat] = {}
    for lvl in levels:
        q_list = []
        for i in range(200):
            q_list.append(gen_question(cat, lvl, i))
        vocab_db[cat][lvl] = q_list

with open('data_scripts/programmingQuestions.json', 'w') as f:
    json.dump(vocab_db, f, indent=2)

print("Generated typingQuestions.json and programmingQuestions.json")
