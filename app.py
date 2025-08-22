
import streamlit as st
from textblob import TextBlob

# -------------------- Setup Page --------------------
st.set_page_config(page_title="MoodMate", page_icon="🎵", layout="wide")

# -------------------- Custom CSS --------------------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Pacifico&display=swap');

    .cover-title {
        font-family: 'Pacifico', cursive;
        font-size: 4.5em;
        color: #6B4B90;
        animation: fadeIn 2s ease-in-out;
        text-align: center;
        margin-top: 2em;
    }

    .cover-subtitle {
        font-family: 'Arial', sans-serif;
        font-size: 1.6em;
        color: #8F00FF;
        text-align: center;
        margin-bottom: 3em;
        animation: fadeIn 2.5s ease-in-out;
    }

    .main {
        background-color: #fdf7ff;
    }
     h3{
            color:#640D5F;
    }
    
    div[data-testid="stHeading"] {
            color:#640D5F;
    }

            
    div[data-testid="stAppViewContainer"] {
        background-color: #fdf7ff;
    }
    div[data-testid="stSidebar"] {
        background-color: #EBDFF5;
    }

    textarea {
        background-color: #f3ebfa !important;
        color: #8F00FF!important;
        font-size: 1em !important;
    }
            highlight{
    background-color:#f1f1f1
    padding: 4 px:
            

}


    label, .stTextArea label, .stMarkdown h2, .stMarkdown h3 {
        color:#8F00FF!important;
        font-weight: bold;
    }

    button[kind="secondary"] {
        background-color: #9B84BC;
        color: white;
    }

    @keyframes fadeIn {
        0% { opacity: 0; transform: translateY(-20px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    </style>
""", unsafe_allow_html=True)

# -------------------- Landing Page --------------------
st.markdown('<div class="cover-title">🎵 MoodMate 🎵</div>', unsafe_allow_html=True)
st.markdown('<div class="cover-subtitle">Your Emotional Companion</div>', unsafe_allow_html=True)

# -------------------- Page Navigation --------------------
if "page" not in st.session_state:
    st.session_state.page = "landing"

if st.session_state.page == "landing":
    if st.button("Start Journaling ✍️"):
        st.session_state.page = "journal"
    st.stop()


# -------------------- Journal Page --------------------
st.subheader("✍️ Write Your Journal Entry")
journal_text = st.text_area("How are you feeling today? Write about your day:")

# -------------------- Music Suggestions --------------------
music_map = {
    "Happy 😊": [
        "🎵 [Happy – Pharrell](https://www.youtube.com/watch?v=ZbZSe6N_BXs)",
        "🎵 [On Top of the World – Imagine Dragons](https://www.youtube.com/watch?v=w5tWYmIOWGk)"
    ],
    "Sad 😔": [
        "🎵 [Fix You – Coldplay](https://www.youtube.com/watch?v=k4V3Mo61fJM)",
        "🎵 [Let Her Go – Passenger](https://www.youtube.com/watch?v=RBumgq5yVrA)"
    ],
    "Neutral 😐": [
        "🎵 [Ocean Eyes – Billie Eilish](https://www.youtube.com/watch?v=viimfQi_pUw)",
        "🎵 [Weightless – Marconi Union](https://www.youtube.com/watch?v=UfcAVejslrU)"
    ],
    "Shocked 😱": [
        "🎵 [Survivor – Destiny’s Child](https://www.youtube.com/watch?v=Wmc8bQoL-J0)",
        "🎵 [Titanium – David Guetta ft. Sia](https://www.youtube.com/watch?v=JRfuAukYTKg)"
    ],
    "Depressed 😞": [
        "🎵 [Hurt – Johnny Cash](https://www.youtube.com/watch?v=vt1Pwfnh5pc)",
        "🎵 [Everybody Hurts – R.E.M.](https://www.youtube.com/watch?v=ijZRCIrTgQc)"
    ],
    "Lonely 😔": [
        "🎵 [Lonely – Akon](https://www.youtube.com/watch?v=6EEW-9NDM5k)",
        "🎵 [The A Team – Ed Sheeran](https://www.youtube.com/watch?v=UAWcs5H-qgQ)"
    ],
    "Confused 😕": [
        "🎵 [Demons – Imagine Dragons](https://www.youtube.com/watch?v=mWRsgZuwf_8)",
        "🎵 [Boulevard of Broken Dreams – Green Day](https://www.youtube.com/watch?v=Soa3gO7tL-c)"
    ],
    "Disappointed 😩": [
        "🎵 [Back to December – Taylor Swift](https://www.youtube.com/watch?v=QUwxKWT6m7U)",
        "🎵 [Someone You Loved – Lewis Capaldi](https://www.youtube.com/watch?v=bCuhuePlP8o)"
    ],
    "Angry 😤": [
        "🎵 [Numb – Linkin Park](https://www.youtube.com/watch?v=kXYiU_JCYtU)",
        "🎵 [Stronger – Kanye West](https://www.youtube.com/watch?v=PsO6ZnUZI0g)"
    ],
    "Excited 😄": [
        "🎵 [Can't Stop the Feeling – Justin Timberlake](https://www.youtube.com/watch?v=ru0K8uYEZWw)",
        "🎵 [Uptown Funk – Mark Ronson ft. Bruno Mars](https://www.youtube.com/watch?v=OPf0YbXqDm0)"
    ],
    "Heartbroken 💔": [
        "🎵 [Someone Like You – Adele](https://www.youtube.com/watch?v=hLQl3WQQoQ0)",
        "🎵 [Let Me Down Slowly – Alec Benjamin](https://www.youtube.com/watch?v=50VNCymT-Cs)"
    ],
    "Relaxed 😌": [
        "🎵 [Weightless – Marconi Union](https://www.youtube.com/watch?v=UfcAVejslrU)",
        "🎵 [Sunset Lover – Petit Biscuit](https://www.youtube.com/watch?v=Ecxt0YzvKCA)"
    ]
}

# -------------------- Mood Detection --------------------
if journal_text:
    blob = TextBlob(journal_text)
    polarity = blob.sentiment.polarity
    text_lower = journal_text.lower()
    detected_mood = None

    if "shocked" in text_lower or "unbelievable" in text_lower:
        detected_mood = "Shocked 😱"
    elif "depressed" in text_lower or "hopeless" in text_lower:
        detected_mood = "Depressed 😞"
    elif "lonely" in text_lower or "alone" in text_lower:
        detected_mood = "Lonely 😔"
    elif "not understand" in text_lower or "confused" in text_lower or "lost" in text_lower:
        detected_mood = "Confused 😕"
    elif "disappointed" in text_lower or "let down" in text_lower:
        detected_mood = "Disappointed 😩"
    elif "angry" in text_lower or "furious" in text_lower:
        detected_mood = "Angry 😤"
    elif "excited" in text_lower or "thrilled" in text_lower:
        detected_mood = "Excited 😄"
    elif "heartbroken" in text_lower or "broken heart" in text_lower:
        detected_mood = "Heartbroken 💔"
    elif "relaxed" in text_lower or "calm" in text_lower:
        detected_mood = "Relaxed 😌"
    elif "happy" in text_lower or "joyful" in text_lower:
        detected_mood = "Happy 😊"
    elif "sad" in text_lower or "unhappy" in text_lower:
        detected_mood = "Sad 😔"
    elif "normal" in text_lower or "fine" in text_lower:
        detected_mood = "Neutral 😐"

    if not detected_mood:
        if polarity >= 0.6:
            detected_mood = "Excited 😄"
        elif polarity >= 0.3:
            detected_mood = "Happy 😊"
        elif polarity <= -0.6:
            detected_mood = "Angry 😤"
        elif polarity <= -0.4:
            detected_mood = "Heartbroken 💔"
        elif polarity <= -0.2:
            detected_mood = "Sad 😔"
        elif -0.1 <= polarity <= 0.1:
            detected_mood = "Neutral 😐"
        else:
            detected_mood = "Relaxed 😌"

    st.success(f"💬 **Detected Mood:** {detected_mood}")
    st.subheader("🎶 Music Recommendations:")
    for song in music_map[detected_mood]:
        st.markdown(song, unsafe_allow_html=True)
