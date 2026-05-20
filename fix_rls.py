import psycopg2
import time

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

        # Enable RLS on all tables
        cur.execute("ALTER TABLE spelling_questions ENABLE ROW LEVEL SECURITY;")
        cur.execute("ALTER TABLE vocab_questions ENABLE ROW LEVEL SECURITY;")
        cur.execute("ALTER TABLE performance_history ENABLE ROW LEVEL SECURITY;")

        # Drop existing policies if any to prevent errors
        try: cur.execute("DROP POLICY IF EXISTS public_read_spelling ON spelling_questions;")
        except: conn.rollback()
        try: cur.execute("DROP POLICY IF EXISTS public_read_vocab ON vocab_questions;")
        except: conn.rollback()
        try: cur.execute("DROP POLICY IF EXISTS anon_insert_performance ON performance_history;")
        except: conn.rollback()
        try: cur.execute("DROP POLICY IF EXISTS anon_select_performance ON performance_history;")
        except: conn.rollback()

        conn.commit()

        # Create policies
        cur.execute("CREATE POLICY public_read_spelling ON spelling_questions FOR SELECT USING (true);")
        cur.execute("CREATE POLICY public_read_vocab ON vocab_questions FOR SELECT USING (true);")
        cur.execute("CREATE POLICY anon_insert_performance ON performance_history FOR INSERT WITH CHECK (true);")
        cur.execute("CREATE POLICY anon_select_performance ON performance_history FOR SELECT USING (true);")

        conn.commit()
        cur.close()
        conn.close()

        print("RLS enabled and configured correctly for all tables!")
        break
    except Exception as e:
        print(f"Connection failed: {e}. Retrying in 5s...")
        time.sleep(5)
