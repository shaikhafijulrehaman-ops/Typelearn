import psycopg2
from psycopg2.extras import execute_batch

typingQuestions = {
  "school": {
    "easy": [
      "apple","ball","cat","dog","egg","fish","girl","hat","ice","juice",
      "kite","lion","milk","nest","orange","pen","queen","rain","sun","tree",
      "umbrella","van","water","xray","yarn","zebra","book","chair","desk","floor",
      "garden","house","ink","jam","key","lamp","moon","night","owl","paper",
      "quiz","road","school","table","uniform","village","window","yellow","zero","bag",
      "cup","drum","earth","flag","game","home","island","joker","king","leaf",
      "market","note","ocean","park","quiet","river","stone","train","unit","voice",
      "watch","xylophone","yard","zip","bread","circle","dance","energy","family","group",
      "happy","idea","jungle","kitten","lesson","music","number","object","planet","question",
      "rocket","signal","teacher","useful","value","winter","yogurt","animal","banana","camera",
      "doctor","engine","forest","gold","health","internet","jacket","knowledge","language","memory",
      "nature","office","people","quality","result","science","travel","universe","victory","writer"
    ],
    "medium": [
      "biology","physics","gravity","fraction","decimal","equation","triangle","molecule","energy","surface",
      "addition","subtraction","division","multiplication","temperature","chemical","reaction","diagram","experiment","formula",
      "oxygen","nitrogen","electron","neutron","planet","galaxy","organism","photos","nutrition","circulation",
      "skeleton","muscular","digestive","ecosystem","magnetism","electricity","evaporation","condensation","solution","mixture",
      "analysis","paragraph","geometry","algebra","percentage","coordinate","parallel","diameter","radius","volume",
      "velocity","acceleration","pressure","density","friction","current","voltage","circuit","network","database",
      "computer","software","hardware","internet","browser","keyboard","monitor","printer","storage","document",
      "research","assignment","chapter","subject","language","education","attendance","communication","learning","knowledge"
    ],
    "hard": [
      "photosynthesis","microorganism","electromagnetic","thermodynamics","environmental","classification","transportation","constitutional","communication",
      "respiration","ecosystem","biodiversity","mathematics","civilization","international","identification","investigation","application",
      "transformation","coordination","representation","interpretation","experimental","characteristic","administration","determination",
      "pharmaceutical","manufacturing","psychological","architectural","extraordinary","responsibility","concentration","conservation",
      "meteorology","astrophysics","electrolysis","biotechnology","nanotechnology","semiconductor","microprocessor","programming"
    ]
  },
  "intermediate": {
    "easy": [
      "atom","force","mass","limit","vector","scalar","area","graph","sine","cosine",
      "tangent","root","matrix","cell","energy","motion","speed","power","charge","light",
      "acid","base","salt","metal","alloy","carbon","oxygen","protein","enzyme","glucose",
      "formula","theory","chapter","record","result","project","college","campus","degree","future"
    ],
    "medium": [
      "calculus","integration","differentiation","electrochemistry","thermodynamics","probability","permutation","combination","equilibrium","kinematics",
      "mechanics","semiconductor","electromagnetic","trigonometry","hydrocarbon","oxidation","reduction","polynomial","coordinate","statistics",
      "communication","presentation","assignment","experiment","molecular","classification","equation","algorithm","database","compiler"
    ],
    "hard": [
      "electromagnetism","electrochemical","biochemistry","thermodynamical","differentiation","microeconomics","macroeconomics","constitutional",
      "photosynthetic","environmentalist","microprocessor","virtualization","multithreading","telecommunication","cybersecurity","artificialintelligence"
    ]
  },
  "degree": {
    "easy": [
      "project","report","record","seminar","topic","research","analysis","design","testing","result",
      "meeting","office","client","service","business","finance","marketing","startup","resume","profile"
    ],
    "medium": [
      "database","presentation","documentation","communication","management","optimization","networking","application","development","deployment",
      "frontend","backend","authentication","authorization","integration","performance","architecture","algorithm","virtualization","automation"
    ],
    "hard": [
      "statisticalanalysis","machinelearning","microservices","containerization","cryptography","cybersecurity","multithreading","virtualmachine",
      "computational","infrastructure","synchronization","distributedsystem","objectoriented","datastructure","artificialintelligence"
    ]
  },
  "btech": {
    "easy": [
      "code","logic","debug","array","stack","queue","loop","class","object","method",
      "server","client","router","switch","cloud","linux","python","java","react","node"
    ],
    "medium": [
      "algorithm","compiler","database","framework","repository","networking","encryption","authentication","virtualization","container",
      "firewall","microservice","deployment","optimization","multithreading","datastructure","inheritance","polymorphism","abstraction","encapsulation"
    ],
    "hard": [
      "microprocessor","artificialintelligence","cybersecurity","operatingsystem","distributedcomputing","containerization","virtualization",
      "synchronization","machinelearning","deeplearning","cryptography","blockchain","compilerdesign","computerarchitecture",
      "networksecurity","parallelcomputing","multithreading","datascience","neuralnetwork","reinforcementlearning"
    ]
  }
}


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

print("Connecting to Supabase...", flush=True)
conn = psycopg2.connect(
    host="db.psxlzjsqtrdtdjudwhrx.supabase.co",
    port=5432,
    user="postgres",
    password="Typelearn@1908",
    database="postgres",
    connect_timeout=10
)
cur = conn.cursor()

print("Connected. Deleting old records...", flush=True)
cur.execute("DELETE FROM spelling_questions;")
cur.execute("DELETE FROM vocab_questions;")
conn.commit()

# Prepare spelling data
spelling_data = []
for cat, levels in typingQuestions.items():
    for lvl, words in levels.items():
        for w in words:
            spelling_data.append((cat, lvl, w))

print(f"Inserting {len(spelling_data)} spelling questions...", flush=True)
execute_batch(cur, "INSERT INTO spelling_questions (category, level, word) VALUES (%s, %s, %s);", spelling_data, page_size=500)

# Prepare vocab data
vocab_data = []
for cat, levels in programmingQuestions.items():
    for lvl, questions in levels.items():
        for q in questions:
            vocab_data.append((cat, lvl, q['question'], q['correctAnswer']))

print(f"Inserting {len(vocab_data)} vocab questions...", flush=True)
execute_batch(cur, "INSERT INTO vocab_questions (category, level, question, answer) VALUES (%s, %s, %s, %s);", vocab_data, page_size=500)

# We also need a performance history table
cur.execute("""
CREATE TABLE IF NOT EXISTS performance_history (
    id SERIAL PRIMARY KEY,
    user_id TEXT,
    name TEXT,
    class TEXT,
    module TEXT,
    level TEXT,
    score REAL,
    accuracy REAL,
    speed REAL,
    correct_answers INTEGER,
    total_attempted INTEGER,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
""")

conn.commit()
cur.close()
conn.close()
print("Successfully cleared DB and inserted new dataset!", flush=True)
