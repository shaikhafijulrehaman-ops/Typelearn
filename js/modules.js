// Module Logic: Fetching, Randomization, Timer, and Scoring

let timer = 0;
let timerID = null;

let m1CurrentIndex = 0;
let m1Pool = [];

let m2CurrentIndex = 0;
let m2Pool = [];
let m2Correct = "";

// State tracking
let attempted = 0;
let correct = 0;

/**
 * Fisher-Yates Shuffle Algorithm
 */
function shuffleArray(array) {
    let currentIndex = array.length, randomIndex;
    while (currentIndex !== 0) {
        randomIndex = Math.floor(Math.random() * currentIndex);
        currentIndex--;
        [array[currentIndex], array[randomIndex]] = [array[randomIndex], array[currentIndex]];
    }
    return array;
}

// ==========================================
// FETCHING DATA FROM SUPABASE
// ==========================================

async function loadTypingQuestions(userClass, level) {
    try {
        const { data, error } = await supabase
            .from('spelling_questions')
            .select('word')
            .eq('category', userClass)
            .eq('level', level);
            
        if (error) throw error;
        
        if (data && data.length > 0) {
            return data.map(row => row.word);
        } else {
            console.warn("No typing data found in Supabase.");
            return ["apple", "ball", "test", "demo"]; // Fallback
        }
    } catch (e) {
        console.error("Supabase Error:", e);
        return ["error", "loading", "data"];
    }
}

async function loadVocabQuestions(userClass, level) {
    try {
        const { data, error } = await supabase
            .from('vocab_questions')
            .select('*')
            .eq('category', userClass)
            .eq('level', level);
            
        if (error) throw error;
        
        if (data && data.length > 0) {
            return data.map(row => {
                return {
                    question: row.question,
                    correctAnswer: row.answer,
                    options: row.options || [row.answer, "Option B", "Option C"]
                };
            });
        } else {
            console.warn("No vocab data found in Supabase.");
            return [{question: "Demo Question", options: ["A", "B", "C"], correctAnswer: "A"}]; // Fallback
        }
    } catch (e) {
        console.error("Supabase Error:", e);
        return [];
    }
}

// ==========================================
// TIMER LOGIC
// ==========================================
function startTimer(duration = 60) {
    stopTimer();
    timer = duration;
    
    timerID = setInterval(() => {
        timer--;
        
        if(currentModule === "m1"){
            document.getElementById("m1-timer").textContent = "Time: " + timer + "s";
        } else {
            document.getElementById("m2-timer").textContent = "Time: " + timer + "s";
        }

        if(timer <= 0) {
            endSession();
        }
    }, 1000);
}

function stopTimer() {
    if(timerID) {
        clearInterval(timerID);
        timerID = null;
    }
}

// ==========================================
// MODULE 1: TYPING / SPELLING
// ==========================================
async function startModule1() {
    document.getElementById("m1-practice").classList.remove("hidden");
    document.getElementById("m1-word").textContent = "Loading questions...";
    document.getElementById("m1-attempts").textContent = "Attempts: 0";
    
    // Reset indices
    m1CurrentIndex = 0;
    attempted = 0;
    correct = 0;

    let bank = await loadTypingQuestions(userClass || 'school', currentLevel);
    m1Pool = shuffleArray([...bank]);
    
    nextM1();
    startTimer(60);
}

function nextM1() {
    if (m1CurrentIndex >= m1Pool.length) {
        // Auto-reshuffle when all 200+ questions are exhausted
        m1Pool = shuffleArray([...m1Pool]);
        m1CurrentIndex = 0;
    }
    
    let word = m1Pool[m1CurrentIndex];
    document.getElementById("m1-word").textContent = word;
    document.getElementById("m1-input").value = "";
    document.getElementById("m1-input").focus();
}

function submitModule1() {
    let typed = document.getElementById("m1-input").value.trim();
    let target = document.getElementById("m1-word").textContent;
    
    if(!typed) return;
    
    attempted++;
    if(typed === target) correct++;
    
    document.getElementById("m1-attempts").textContent = "Attempts: " + attempted;
    
    m1CurrentIndex++; // Move to next non-repeating word
    nextM1();
}

// ==========================================
// MODULE 2: PROGRAMMING VOCAB
// ==========================================
async function startModule2() {
    document.getElementById("m2-practice").classList.remove("hidden");
    document.getElementById("m2-question").textContent = "Loading questions...";
    document.getElementById("m2-attempts").textContent = "Attempts: 0";

    m2CurrentIndex = 0;
    attempted = 0;
    correct = 0;

    let bank = await loadVocabQuestions(userClass || 'school', currentLevel);
    m2Pool = shuffleArray([...bank]);
    
    nextM2();
    startTimer(60);
}

function nextM2() {
    if (m2CurrentIndex >= m2Pool.length) {
        // Auto-reshuffle when all 200+ questions exhausted
        m2Pool = shuffleArray([...m2Pool]);
        m2CurrentIndex = 0;
    }

    let qObj = m2Pool[m2CurrentIndex];
    m2Correct = qObj.correctAnswer;
    document.getElementById("m2-question").textContent = qObj.question;

    let opts = [...qObj.options];
    shuffleArray(opts);

    // If options array is smaller than 3 or 4, handle safely
    // Our UI has 3 buttons originally. Let's populate up to 3.
    for(let i=0; i<3; i++) {
        let btn = document.getElementById("m2-opt-"+i);
        if (opts[i]) {
            btn.style.display = "block";
            btn.textContent = opts[i];
        } else {
            btn.style.display = "none";
        }
    }
}

function chooseOption(i) {
    let chosen = document.getElementById("m2-opt-"+i).textContent;
    attempted++;
    if(chosen === m2Correct) correct++;
    
    document.getElementById("m2-attempts").textContent = "Attempts: " + attempted;
    
    m2CurrentIndex++; // Move pointer
    nextM2();
}

// ==========================================
// RESULT & PERFORMANCE CALCULATION
// ==========================================
function endSession() {
    stopTimer();
    
    let metrics = {};
    
    if (currentModule === "m1") {
        // Typing Module: Spelling Accuracy = 60%, Typing Speed = 40%
        let accuracy = attempted > 0 ? (correct / attempted) * 100 : 0;
        let speed = attempted; // answers per minute
        
        // Example formula mapping speed to a 0-100 scale (Assuming 40 words/min is 100%)
        let speedScore = Math.min((speed / 40) * 100, 100); 
        
        let overall = (accuracy * 0.6) + (speedScore * 0.4);
        
        metrics = {
            accuracy: parseFloat(accuracy.toFixed(1)),
            speed: speed,
            score: parseFloat(overall.toFixed(1)),
            correct_answers: correct,
            total_attempted: attempted
        };
        
        document.getElementById("result-title").textContent = "Typing Result";
        document.getElementById("result-accuracy").textContent = metrics.accuracy + "% Accuracy";
        document.getElementById("result-speed").textContent = metrics.speed + " words/min";
        document.getElementById("result-overall").textContent = metrics.score + " / 100 Overall";
        
    } else {
        // Vocab Module: Accuracy, Correct Count, Overall
        let accuracy = attempted > 0 ? (correct / attempted) * 100 : 0;
        
        metrics = {
            accuracy: parseFloat(accuracy.toFixed(1)),
            correct_answers: correct,
            total_attempted: attempted,
            score: parseFloat(accuracy.toFixed(1)) // For vocab, score is just accuracy
        };

        document.getElementById("result-title").textContent = "Vocabulary Result";
        document.getElementById("result-accuracy").textContent = metrics.accuracy + "% Accuracy";
        document.getElementById("result-speed").textContent = metrics.correct_answers + " Correct Answers";
        document.getElementById("result-overall").textContent = metrics.score + " / 100 Overall";
    }

    // Save to Firebase
    savePerformanceRecord(currentModule, metrics);

    showScreen("screen-result");
}

document.addEventListener("DOMContentLoaded", () => {
    const m1Input = document.getElementById("m1-input");
    if (m1Input) {
        m1Input.addEventListener("keypress", function(e) {
            if (e.key === "Enter") {
                submitModule1();
            }
        });
    }
});
