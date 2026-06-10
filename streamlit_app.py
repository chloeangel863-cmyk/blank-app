import streamlit as st

# Set page configuration for a vintage look
st.set_page_config(page_title="1920s Lexicon Dashboard", page_icon="📜", layout="centered")

# Custom CSS to give it a vintage/literary vibe
st.markdown("""
    <style>
    .reportview-container { background: #fdfbf7; }
    h1 { color: #1c2d37; font-family: 'Georgia', serif; border-bottom: 2px solid #d4af37; padding-bottom: 10px; }
    h3 { color: #8b5a2b; font-family: 'Georgia', serif; }
    .stTextInput>div>div>input { background-color: #faf6f0; font-family: 'Courier New', monospace; }
    .style-box { padding: 15px; border-radius: 5px; background-color: #f5efe6; border-left: 5px solid #d4af37; margin-bottom: 15px; }
    </style>
""", unsafe_allow_html=True)

st.title("📜 The 1920s Writer's Synonym Dashboard")
st.write("Translate modern vocabulary into the prose of the Lost Generation and the Jazz Age.")

# Dictionary database of 1920s equivalents
vocab_db = {
    "quickly": {
        "fitzgerald": {"words": ["Precipitately", "In a flash", "Fleetly"], "example": "The afternoon dissolved precipitately into a golden twilight."},
        "hemingway": {"words": ["Fast", "Suddenly", "With a clean stroke"], "example": "He drank the whiskey fast and stood up."},
        "slang": {"words": ["Amscray", "On the fly", "Like a shot"], "example": "He made tracks and got out of there like a shot."}
    },
    "alcohol": {
        "fitzgerald": {"words": ["Champagne", "Chartreuse", "Liquid amber", "Intoxicated"], "example": "They drifted down the hall, high on champagne and promises."},
        "hemingway": {"words": ["Grappa", "Whiskey", "Wine", "Clear liquor"], "example": "The wine was cold and tasted of the skin it was kept in."},
        "slang": {"words": ["Giggle water", "Hooch", "Moonshine", "The real McCoy"], "example": "She poured a heavy dose of giggle water into her glass."}
    },
    "attractive": {
        "fitzgerald": {"words": ["Radiant", "Gorgeously dressed", "Luminous", "Flamboyant"], "example": "She turned to him with a radiant, careless smile."},
        "hemingway": {"words": ["Fine", "Good-looking", "Cleanly built"], "example": "She was a fine girl and she looked good in the wool sweater."},
        "slang": {"words": ["The cat's pajamas", "A chic", "Sheba (for women)", "Sheikh (for men)"], "example": "That new dancer is the absolute cat's pajamas."}
    },
    "rich": {
        "fitzgerald": {"words": ["Plutocratic", "Opulent", "Ostentatious", "Golden"], "example": "Her voice was full of money, a golden, careless cadence."},
        "hemingway": {"words": ["Wealthy", "Having money"], "example": "They were wealthy people who fished out of Havana."},
        "slang": {"words": ["In the chips", "Loaded", "Sitting pretty"], "example": "Ever since his bootlegging run, he’s been sitting pretty."}
    },
    "tired": {
        "fitzgerald": {"words": ["World-weary", "Exhausted with illusions", "Jaded"], "example": "He felt jaded, worn thin by the frantic tempo of New York."},
        "hemingway": {"words": ["Dead tired", "Heavy", "Worn down"], "example": "His arms were heavy from fighting the fish all day."},
        "slang": {"words": ["All in", "Pooped", "Bushwa'd"], "example": "After three hours of dancing the Charleston, I am absolutely all in."}
    }
}

# User Input
search_word = st.text_input("Enter a modern concept (e.g., quickly, alcohol, attractive, rich, tired):").strip().lower()

if search_word:
    if search_word in vocab_db:
        data = vocab_db[search_word]
        
        st.markdown(f"## Synonyms for *'{search_word.capitalize()}'*")
        
        # Fitzgerald Column
        st.markdown("### 🥂 F. Scott Fitzgerald Style (Lyrical & Grand)")
        st.markdown(f"<div class='style-box'><b>Terms:</b> {', '.join(data['fitzgerald']['words'])}<br><br><i><b>In a sentence:</b> \"{data['fitzgerald']['example']}\"</i></div>", unsafe_allow_html=True)
        
        # Hemingway Column
        st.markdown("### 🪵 Ernest Hemingway Style (Direct & Hard)")
        st.markdown(f"<div class='style-box'><b>Terms:</b> {', '.join(data['hemingway']['words'])}<br><br><i><b>In a sentence:</b> \"{data['hemingway']['example']}\"</i></div>", unsafe_allow_html=True)
        
        # 1920s Slang
        st.markdown("### 🎷 Jazz Age Slang / Vernacular")
        st.markdown(f"<div class='style-box'><b>Terms:</b> {', '.join(data['slang']['words'])}<br><br><i><b>In a sentence:</b> \"{data['slang']['example']}\"</i></div>", unsafe_allow_html=True)
        
    else:
        st.warning("Word not found in the 1920s database yet! Try 'quickly', 'alcohol', 'attractive', 'rich', or 'tired'.")
else:
    st.info("Type a word above to see its 1920s literary equivalent.")
