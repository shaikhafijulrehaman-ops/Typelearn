// Initialize Supabase
const supabaseUrl = 'https://psxlzjsqtrdtdjudwhrx.supabase.co';
const supabaseKey = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InBzeGx6anNxdHJkdGRqdWR3aHJ4Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzkyNjgxMTMsImV4cCI6MjA5NDg0NDExM30.EeljIgKPzNbmpeswKeP6tmr80KO1C6PyLxJ-y0xLaFY';

const supabase = window.supabase.createClient(supabaseUrl, supabaseKey);

// A simple local session tracking
const localUserId = 'user_' + Math.random().toString(36).substr(2, 9);
