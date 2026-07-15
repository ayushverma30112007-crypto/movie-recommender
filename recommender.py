"""
recommender.py
---------------
Core logic for a content-based Movie Recommendation System.

How it works:
1. For every movie we combine its genres, keywords, cast and director into
   one "tags" text string.
2. We convert all the tags into numeric vectors using TF-IDF
   (Term Frequency - Inverse Document Frequency).
3. We compute the cosine similarity between every pair of movies. Movies
   with similar tags end up with a similarity score close to 1.
4. To recommend movies similar to a given title, we look up its row in the
   similarity matrix and return the movies with the highest scores.

This is called "content-based filtering" because recommendations are based
purely on the *content* (genre/cast/etc.) of the movies themselves, not on
other users' ratings (that would be "collaborative filtering").
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MovieRecommender:
    def __init__(self, csv_path: str = "movies.csv"):
        self.df = pd.read_csv(csv_path)
        self.df = self.df.fillna("")
        self._build_similarity_matrix()

    def _build_similarity_matrix(self):
        # Combine relevant text fields into a single "tags" string per movie.
        # Cast and director are repeated a couple of times to give them a
        # bit more weight relative to the (usually longer) overview text.
        self.df["tags"] = (
            self.df["Movie_Genre"] + " " +
            self.df["Movie_Keywords"] + " " +
            self.df["Movie_Cast"] + " " +
            self.df["Movie_Director"] + " " +
            self.df["Movie_Director"] + " " +  # extra weight
            self.df["Movie_Overview"]
        ).str.lower()

        # TF-IDF turns text into numeric vectors. stop_words='english' removes
        # common filler words ("the", "and", ...) that don't help similarity.
        vectorizer = TfidfVectorizer(stop_words="english", max_features=15000)
        tfidf_matrix = vectorizer.fit_transform(self.df["tags"])

        # Cosine similarity measures the angle between two vectors - the
        # smaller the angle, the more similar the movies.
        self.similarity_matrix = cosine_similarity(tfidf_matrix)

        # Quick lookup from a lowercase title to its row index
        self.title_to_index = pd.Series(
            self.df.index, index=self.df["Movie_Title"].str.lower()
        )

    def get_all_titles(self):
        return sorted(self.df["Movie_Title"].tolist())

    def find_closest_title(self, query: str):
        """Find the closest matching title to a user's (possibly partial /
        misspelled) search query using simple substring matching."""
        query = query.lower().strip()
        if query in self.title_to_index:
            return self.df.loc[self.title_to_index[query], "Movie_Title"]

        matches = self.df[self.df["Movie_Title"].str.lower().str.contains(query, na=False)]
        if len(matches) > 0:
            # prefer the most popular match if there are several
            matches = matches.sort_values("Movie_Popularity", ascending=False)
            return matches.iloc[0]["Movie_Title"]
        return None

    def recommend(self, title: str, top_n: int = 8):
        """Return the top_n movies most similar to `title`."""
        matched_title = self.find_closest_title(title)
        if matched_title is None:
            return None, []

        idx = self.title_to_index[matched_title.lower()]
        # in rare cases duplicate titles can produce a Series instead of a scalar
        if isinstance(idx, pd.Series):
            idx = idx.iloc[0]

        scores = list(enumerate(self.similarity_matrix[idx]))
        scores = sorted(scores, key=lambda x: x[1], reverse=True)

        # skip index 0 because the movie itself will always be the top match
        top_indices = [i for i, score in scores[1: top_n + 1]]

        results = self.df.iloc[top_indices][
            ["Movie_Title", "Movie_Genre", "Movie_Vote", "Movie_Release_Date"]
        ].copy()
        results["similarity"] = [round(scores[i + 1][1], 3) for i in range(len(top_indices))]
        return matched_title, results.to_dict("records")


if __name__ == "__main__":
    # quick manual test
    rec = MovieRecommender("movies.csv")
    matched, results = rec.recommend("The Dark Knight", top_n=5)
    print(f"Because you liked: {matched}\n")
    for r in results:
        print(f"  {r['Movie_Title']} ({r['Movie_Release_Date']}) - similarity {r['similarity']}")
