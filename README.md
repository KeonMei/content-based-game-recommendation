# 🎮 Game Recommendation System (NLP)

A **content-based video game recommendation system** built with **Python and Natural Language Processing (NLP)**.

The system analyzes **game descriptions, genres, and tags** and recommends similar games based on a user's query.

Example:

Input:

```
I want to play a game with open world and zombie
```

Output:

```
Walking Zombie 2
ZomDay
Unturned
Night of the Dead
No More Room in Hell
```

---

# 🚀 Features

* NLP-based game recommendations
* Semantic search using **Sentence Transformers**
* Content-based filtering
* Ranking based on:

  * similarity
  * review score
  * popularity
* Query normalization with gaming synonyms
* Works with **90,000+ games dataset**

---

# 🧠 How It Works

The recommendation pipeline:

```
User Query
     ↓
Query Normalization
     ↓
Sentence Transformer Embedding
     ↓
Cosine Similarity Search
     ↓
Ranking (similarity + reviews + popularity)
     ↓
Top 5 Recommended Games
```

The system understands semantic meaning.
For example:

```
shooter → FPS games
battle royale → PUBG / Apex
RPG → fantasy role-playing games
```

---

# 📂 Project Structure

```
game-recommendation-system-nlp
│
├── data
│
├── src
│   ├── load_data.py
│   ├── preprocessing.py
│   ├── embeddings_model.py
│   ├── query_processing.py
│   └── recommender.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

# 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Sentence Transformers
* Natural Language Processing (NLP)

---

# 📊 Dataset

This project uses a dataset containing **~90,000 Steam games**.

The dataset includes:

* game name
* description
* genres
* tags
* positive reviews
* negative reviews

Download the dataset from Kaggle:

https://www.kaggle.com/datasets/artermiloff/steam-games-dataset

Download the file:

```
games_march2025_cleaned.csv
```

Place it inside the **data/** folder:

```
project-folder
│
├── data
│   └── games_march2025_cleaned.csv
│
├── src
├── main.py
└── requirements.txt
```

---

# 📦 Installation

Clone the repository:

```
git clone https://github.com/yourusername/game-recommendation-system-nlp.git
```

Go to the project folder:

```
cd game-recommendation-system-nlp
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# ▶️ Running the Project

Run the recommendation system:

```
python main.py
```

Example:

```
Describe the game: shooter
```

Output:

```
Counter-Strike 2
Valorant
Call of Duty
Battlefield
Apex Legends
```

---

# 📈 Ranking Logic

Games are ranked using the following scoring formula:

```
final_score =
0.80 * similarity +
0.15 * review_score +
0.05 * popularity
```

Where:

```
review_score = positive / (positive + negative)
```

This helps prioritize:

* relevant games
* high-quality games
* popular games

---

# 🔮 Possible Improvements

Future improvements could include:

* Streamlit web interface
* FAISS vector search
* Collaborative filtering
* Game clustering
* User-based recommendations

---

# 👨‍💻 Author

This project was created as a **machine learning and data analysis project** focused on:

* NLP
* Recommendation Systems
* Content-Based Filtering
