# 🎬 Movie Recommendation System

A content-based movie recommender that suggests similar movies based on
genre, keywords, cast, and director — using **TF-IDF** and **cosine
similarity**. Includes an interactive **Streamlit** web app.

## 🎥 Demo

Pick any movie from the dropdown (~4,700 movies included), and instantly
get a ranked list of similar movies with a match percentage.

## 🧠 How it works (content-based filtering)

1. For each movie, combine its **genre**, **keywords**, **cast**, and
   **director** into one "tags" text string.
2. Convert every movie's tags into a numeric vector using **TF-IDF**
   (Term Frequency - Inverse Document Frequency) — this weighs words by how
   distinctive they are.
3. Compute the **cosine similarity** between every pair of movies — how
   "close" their vectors are.
4. To recommend movies similar to a title, look up its most similar movies
   by similarity score.

This differs from *collaborative filtering* (which uses other users'
ratings) — here, recommendations come purely from each movie's own
attributes, so it works well even for a brand new catalog with no user
ratings yet.

## 📁 Project structure

```
movie-recommender/
├── app.py             # Streamlit web app
├── recommender.py      # Core recommendation engine (TF-IDF + cosine similarity)
├── movies.csv          # Dataset (~4,700 movies: title, genre, cast, etc.)
├── requirements.txt
└── README.md
```

## 🚀 Getting started (run it locally)

1. **Clone your repo** (after you've pushed it to GitHub — see below):
   ```bash
   git clone https://github.com/<your-username>/movie-recommender.git
   cd movie-recommender
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**:
   ```bash
   streamlit run app.py
   ```
   Your browser will open at `http://localhost:8501`.

### Command-line quick test (no web app)

You can also test the recommendation engine directly from the terminal:
```bash
python recommender.py
```
This prints 5 movies similar to "The Dark Knight" as a sanity check. Feel
free to edit the title inside `recommender.py`'s `__main__` block to try
other movies.

## ☁️ Deploying so you have a live link to share

The easiest free option is **Streamlit Community Cloud**:

1. Push this project to a **public** GitHub repository (steps below).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with
   GitHub.
3. Click **"New app"**, select your repo, branch (`main`), and set the
   main file path to `app.py`.
4. Click **Deploy**. In a minute or two you'll get a live public URL like
   `https://your-app-name.streamlit.app` — this is the link you can share
   along with your GitHub repo link.

## 📤 Pushing this project to GitHub

```bash
cd movie-recommender
git init
git add .
git commit -m "Movie Recommendation System - content-based filtering"
git branch -M main
git remote add origin https://github.com/<your-username>/movie-recommender.git
git push -u origin main
```

(Create the empty repository first at github.com/new — don't initialize it
with a README there, since this project already has one.)

## 🛠️ Tech stack

- Python
- pandas (data handling)
- scikit-learn (TF-IDF vectorizer + cosine similarity)
- Streamlit (web app)

## 📊 Dataset

`movies.csv` includes ~4,700 movies with title, genre, keywords, cast,
director, overview, vote average, and release date — enough to give
meaningful recommendations without needing to download anything extra.
