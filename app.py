import streamlit as st
import time

# --- הגדרת השאלות ---
# כאן מכניסים את כל השאלות שחילצנו מה-PDF
quiz_data = [
    {
        "question": "מה מהבאים אינו תפקיד של ויטמינים?",
        "options": ["משמשים כמולקולות עזר לאנזימים", "לוקחים חלק בספיגת חומרים", "מהווים מקור ליצירת אנרגיה", "מסייעים ביצירת רקמות ועצמות"],
        "answer": "מהווים מקור ליצירת אנרגיה",
        "explanation": "ויטמינים חיוניים לתפקוד הגוף אך אינם מספקים קלוריות (אנרגיה) כמו פחמימות ושומנים."
    },
    {
        "question": "איזו תכונה מתארת נכונה את האנזימים?",
        "options": ["כל אנזים ספציפי לתהליך מסוים", "נוכחותם מזרזת תהליכים כימיים", "הינם חלבונים", "כל התשובות נכונות"],
        "answer": "כל התשובות נכונות",
        "explanation": "אנזימים הם זרזים ביולוגיים (חלבונים) הפועלים באופן ספציפי."
    },
    {
        "question": "מה מהבאים נכון לגבי חומצות אמינו?",
        "options": ["ישנן 40 חומצות אמינו שונות", "מהוות בסיס ליצירת חומצות שומן", "סדר חומצות האמינו קובע את המבנה הראשוני", "אינן מכילות חנקן"],
        "answer": "סדר חומצות האמינו קובע את המבנה הראשוני",
        "explanation": "רצף חומצות האמינו הוא המגדיר את זהות החלבון ומבנהו הראשוני."
    },
    {
        "question": "מה נכון לגבי פרוטון?",
        "options": ["יותר ניוטרונים מפרוטונים = יון חיובי", "הוא חלקיק טעון שלילית", "חלקיק חסר מטען חשמלי", "קובע איזה יסוד יהיה האטום"],
        "answer": "קובע איזה יסוד יהיה האטום",
        "explanation": "מספר הפרוטונים (המספר האטומי) הוא זה שמגדיר את זהות היסוד."
    },
    {
        "question": "מה נכון לגבי תרכובת אורגנית?",
        "options": ["תמיד מכילה חמצן", "מקורה בחי או בצומח", "תמיד מכילה זרחן", "תמיד בסיסית"],
        "answer": "מקורה בחי או בצומח",
        "explanation": "בהקשר הקורס, תרכובות אורגניות הן כאלו שמקורן בעולם החי ומכילות פחמן."
    }
]

# --- הגדרות עיצוב וניהול משחק ---

# אתחול משתנים (שמירת ניקוד ומיקום נוכחי)
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'game_over' not in st.session_state:
    st.session_state.game_over = False
if 'user_answer' not in st.session_state:
    st.session_state.user_answer = None

# כותרת האתר
st.title("🧬 חידון ביולוגיה וכימיה של התא")
st.markdown("בחרו את התשובה הנכונה ביותר. בהצלחה!")

# פונקציה לאיפוס המשחק
def restart_game():
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.game_over = False
    st.session_state.user_answer = None

# --- לוגיקת המשחק ---

if st.session_state.game_over:
    # מסך סיום
    st.balloons()
    st.success(f"המשחק נגמר! הניקוד שלך: {st.session_state.score} מתוך {len(quiz_data)}")
    
    # חישוב ציון באחוזים
    percentage = (st.session_state.score / len(quiz_data)) * 100
    if percentage > 80:
        st.write("🏆 עבודה מצוינת! את/ה שולט/ת בחומר.")
    elif percentage > 50:
        st.write("👍 נחמד מאוד, אבל כדאי לחזור קצת על החומר.")
    else:
        st.write("📚 כדאי לחזור לסיכומים ולנסות שוב.")
        
    st.button("התחל מחדש 🔄", on_click=restart_game)

else:
    # הצגת השאלה הנוכחית
    question_data = quiz_data[st.session_state.current_question]
    
    # סרגל התקדמות
    progress = (st.session_state.current_question) / len(quiz_data)
    st.progress(progress)
    st.write(f"שאלה {st.session_state.current_question + 1} מתוך {len(quiz_data)}")

    st.subheader(question_data['question'])

    # יצירת טופס לתשובה כדי שהעמוד לא יתרענן מיד בלחיצה
    with st.form(key='quiz_form'):
        user_choice = st.radio("בחר תשובה:", question_data['options'], key="radio_option")
        submit_button = st.form_submit_button(label='בדיקה ✅')

    if submit_button:
        st.session_state.user_answer = user_choice
        
        if user_choice == question_data['answer']:
            st.success("תשובה נכונה! 🎉")
            # עדכון ניקוד רק אם זו הפעם הראשונה שעונים על השאלה הזו בסשן הזה (מונע רמאות בלחיצות כפולות)
            if 'last_q_answered' not in st.session_state or st.session_state.last_q_answered != st.session_state.current_question:
                st.session_state.score += 1
                st.session_state.last_q_answered = st.session_state.current_question
        else:
            st.error(f"תשובה שגויה. התשובה הנכונה היא: {question_data['answer']}")
        
        st.info(f"💡 הסבר: {question_data['explanation']}")
        
        # כפתור מעבר לשאלה הבאה (מופיע רק אחרי שענו)
        time.sleep(1) # השהייה קטנה
        if st.session_state.current_question < len(quiz_data) - 1:
            if st.button("לשאלה הבאה ➡️"):
                st.session_state.current_question += 1
                st.rerun()
        else:
            if st.button("סיום משחק 🏁"):
                st.session_state.game_over = True
                st.rerun()