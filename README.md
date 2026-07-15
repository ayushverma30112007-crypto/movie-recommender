# 🎬 Movie Recommendation System

A **content-based movie recommendation engine** that suggests similar movies based on genre, cast, director, and plot keywords — powered by **TF-IDF** and **cosine similarity**, wrapped in an interactive **Streamlit** web app.

> Pick a movie you like → get instant, ranked recommendations with a similarity score.

**Live link **: https://movie-recommender-khqyqnetp4isvslpgkamrk.streamlit.app/

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Dataset](#-dataset)
- [Deployment](#-deployment)
- [Future Improvements](#-future-improvements)
- [License](#-license)

---

## 🔍 Overview

This project implements a **content-based filtering** recommendation system — the same core idea behind "You may also like" sections on streaming platforms. Instead of relying on other users' ratings (collaborative filtering), it analyzes each movie's own attributes — genre, cast, director, and keywords — to find and rank the most similar titles in the catalog.

Built as a hands-on machine learning project covering **text vectorization**, **similarity search**, and **deploying an ML app** end-to-end.

---

## ✨ Features

- 🔎 Search and select from **~4,700 real movies**
- 🎯 Get the top N most similar movies, ranked by similarity score
- 📊 See genre, release date, rating, and match percentage for each recommendation
- ⚡ Fast, fully offline recommendations — no external API calls, no API key required
- 🖥️ Clean, interactive web interface built with Streamlit

---

## 🧠 How It Works

1. **Feature combination** — For every movie, genre, keywords, cast, and director are merged into a single text string ("tags").
2. **Vectorization (TF-IDF)** — Each movie's tags are converted into a numeric vector using Term Frequency–Inverse Document Frequency, which weighs distinctive words more heavily than common ones.
3. **Similarity scoring (Cosine Similarity)** — The angle between every pair of movie vectors is measured; a smaller angle means the movies are more alike.
4. **Ranking** — For a selected movie, the catalog is sorted by similarity score and the top matches are returned.

```
Movie tags → TF-IDF vectors → Cosine similarity matrix → Top-N recommendations
```

---

## 🛠 Tech Stack

| Layer            | Technology                      |
|-------------------|----------------------------------|
| Language          | Python 3                        |
| Data handling     | pandas                          |
| ML / Similarity   | scikit-learn (TF-IDF, cosine similarity) |
| Web app           | Streamlit                       |

---

## 📁 Project Structure

```
movie-recommender/
├── app.py             # Streamlit web app (UI)
├── recommender.py      # Core recommendation engine
├── movies.csv           # Dataset (~4,700 movies)
├── requirements.txt      # Python dependencies
└── README.md
```

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/ayushverma30112007-crypto/movie-recommender.git
cd movie-recommender

# 2. Create a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Usage

**Run the web app:**
```bash
streamlit run app.py
```
Opens automatically at `http://localhost:8501`.

**Or test the engine directly from the command line:**
```bash
python recommender.py
```
Prints the top 5 movies similar to a sample title as a quick sanity check.

---

## 📊 Dataset

`movies.csv` contains ~4,700 movies with the following fields used for recommendations:

| Column          | Description                          |
|------------------|----------------------------------------|
| Movie_Title      | Movie name                            |
| Movie_Genre      | Genre(s)                              |
| Movie_Keywords   | Plot keywords/tags                    |
| Movie_Cast       | Lead cast                             |
| Movie_Director   | Director                              |
| Movie_Overview   | Plot summary                          |
| Movie_Vote       | Average rating                        |
| Movie_Release_Date | Release date                        |

No external API or internet connection is required — everything runs locally on this dataset.

---

## ☁️ Deployment

This app is deployed for free using **[Streamlit Community Cloud](https://share.streamlit.io)**:

1. Push the repository to GitHub (already done ✅)
2. Go to [share.streamlit.io](https://share.streamlit.io) → sign in with GitHub
3. Click **New app** → select this repo → branch `main` → main file `app.py`
4. Click **Deploy**

🔗 **Live app:** _https://movie-recommender-khqyqnetp4isvslpgkamrk.streamlit.app/_

---

## 🚀 Future Improvements

- Add movie posters via a poster/image dataset
- Combine with collaborative filtering (user ratings) for a hybrid recommender
- Add a search-as-you-type autocomplete for movie titles
- Deploy with a larger, more recent movie dataset

---

## 📄 License

This project is open source and available for learning purposes.

---

**Built by Ayush Verma** as part of a machine learning practice project.
