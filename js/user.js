// User & Performance Tracking Logic

async function savePerformanceRecord(moduleType, metrics) {
    try {
        const record = {
            user_id: localUserId, // from database.js
            name: userName, // Global from app.js
            class: userClass,
            module: moduleType,
            level: currentLevel,
            accuracy: metrics.accuracy,
            speed: metrics.speed || null,
            score: metrics.score,
            correct_answers: metrics.correct_answers,
            total_attempted: metrics.total_attempted
        };

        // Save session history
        const { data, error } = await supabase
            .from('performance_history')
            .insert([record]);

        if (error) throw error;
        
        console.log("Performance saved successfully to Supabase.");
    } catch (error) {
        console.error("Error saving performance:", error);
    }
}
