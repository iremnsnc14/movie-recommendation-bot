from datasets import load_dataset
from collections import defaultdict
import random
import streamlit as st

# 1️⃣ Başlık
st.title("🎬 Movie Recommendation Bot")
st.write("Loading dataset, please wait... ⏳")

# 2️⃣ Veri setini yükle
ds = load_dataset("adrienheymans/imdb-movie-genres")
train_ds = ds['train']

# 3️⃣ Türlere göre grupla
genre_groups = defaultdict(list)
for item in train_ds:
    title = item['title']
    genre = item['genre'].lower()
    genre_groups[genre].append(title)

st.write("Dataset loaded! ✅")

# 4️⃣ Dropdown ve buton
genre_list = sorted([g.capitalize() for g in genre_groups.keys()])
selected_genre = st.selectbox("Choose a genre:", genre_list)

if st.button("Get Recommendations"):
    genre_lower = selected_genre.lower()
    if genre_lower in genre_groups:
        suggestions = random.sample(genre_groups[genre_lower], min(5, len(genre_groups[genre_lower])))
        st.write(f"Here are some {selected_genre} movie recommendations:")
        for movie in suggestions:
            st.write(f"- {movie}")
    else:
        st.write(f"Sorry, we couldn't find any movies in the {selected_genre} genre.")
