# --- 1. CORE DATA & MATH LIBRARIES ---
import numpy as np   # Kyun: Numerical arrays, NaN values, aur math operations ke liye. Change kiya toh manual loops/lists slow honge.
import pandas as pd # Kyun: Tabular DataFrame banane, cleaning, aur filtering ke liye. Change kiya toh structured tabular ops mushkil honge.

# --- 2. NLP LIBRARIES (NLTK, spaCy, TF-IDF) ---
import nltk  # Kyun: Classical NLP (stopwords, lemmatization/stemming). Alternative: spaCy ya regex cleaning.
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import spacy # Kyun: Fast industrial NLP pipeline (POS, NER, lemmatization). Alternative: NLTK ya HuggingFace/Transformers.
from sklearn.feature_extraction.text import TfidfVectorizer # Kyun: Text ko TF-IDF numeric matrix mein badalne ke liye. Alternative: CountVectorizer, Word2Vec, fastText, ya LLM embeddings.

# --- 3. VISUALIZATION LIBRARIES (Seaborn, Plotly) ---
import seaborn as sns # Kyun: Quick statistical charts (heatmaps/boxplots). Alternative: Matplotlib directly ya Altair.
import plotly.express as px # Kyun: Interactive browser charts (hover/zoom). Alternative: Bokeh, Matplotlib, ya Streamlit native charts.

# --- 4. ML & PREPROCESSING (scikit-learn + Alternative Models) ---
from sklearn.model_selection import train_test_split # Kyun: Data ko train aur test sets mein baantne ke liye taaki leakage/overfitting check ho.
from sklearn.compose import ColumnTransformer # Kyun: Text (TF-IDF) aur numeric columns ko alag-alag transform karke combine karne ke liye.
from sklearn.pipeline import Pipeline # Kyun: Preprocessing + model ko ek single clean flow mein bandhne ke liye (prevents data leakage).
from sklearn.impute import SimpleImputer # Kyun: Missing (NaN/None) values bharne ke liye. Alternative: IterativeImputer, KNNImputer, ya dropna().
from sklearn.preprocessing import StandardScaler # Kyun: Numeric features ko scale karne ke liye. Random Forest ko zaroorat nahi hoti, par LogisticRegression/SVM ke liye zaroori hota hai.
from sklearn.ensemble import RandomForestClassifier # Kyun: Non-linear tabular + text features par strong baseline ensemble model (trees ki majority vote).
# Alternatives to RandomForestClassifier:
# - LogisticRegression / LinearSVC: High-dimensional TF-IDF text ke liye bahut fast aur strong baseline.
# - HistGradientBoostingClassifier / XGBoost / LightGBM: Accurately boosting trees use karni ho toh; aksar Random Forest se behtar accuracy dete hain.
# - MultinomialNB: Text classification ke liye super fast probabilistic baseline.
from sklearn.metrics import accuracy_score, classification_report

# --- 5. WEB / DASHBOARD FRAMEWORK (Streamlit) ---
import streamlit as st # Kyun: Script/analysis ko interactive web UI mein dikhane ke liye. Alternative: Gradio, Dash, FastAPI + React.


# =====================================================================
# STEP A: RANDOM DATAFRAME CREATION (With Nulls / NaN & Text + Numbers)
# =====================================================================
# Kyun: Ek sample dataset banaya jisme review text, price, rating, aur missing values (None/np.nan) dono hain.
# Change kiya: Agar real CSV/SQL/API data loge toh `pd.read_csv("data.csv")` se load hoga.
raw_data = {
    "review_text": [
        "Awesome battery life and fast charging",
        "Terrible screen quality, broke in two days",
        None,  # Missing text value -> age impute/handle karenge
        "Good camera for the price, value for money",
        "Slow performance and heating issue",
        "Super smooth display and great speakers",
        "Average build quality, nothing special",
        "Worst support experience ever, waste of money",
        "Battery drains fast on heavy gaming",
        "Solid build, clean UI, loving it",
        "Lagging a lot after update",
        "Great value deal during sale",
    ],
    "price": [15000, 12000, np.nan, 18000, 22000, 25000, 14000, 11000, np.nan, 20000, 16000, 13000],
    "rating": [4.5, 1.5, 3.0, 4.0, 2.0, np.nan, 3.0, 1.0, 2.0, 4.5, 1.5, 4.0],
    # Target (jo predict karna hai): 1 = Positive/Recommended (rating >= 3.5), 0 = Not Recommended
    "is_recommended": [1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1],
}

df = pd.DataFrame(raw_data)

# Print kahan aur kaise kar rahe hain:
# 1) Terminal/Console mein `print(...)` se debug/log output aata hai.
# 2) Streamlit app chalane par (`streamlit run app.py`) `st.write()` / `st.dataframe()` se browser UI mein render hota hai.
print("Initial DataFrame shape:", df.shape)
print("Missing values per column before handling:\n", df.isna().sum())
# Tentative Output (Step A):
# Initial DataFrame shape: (12, 4)
# Missing values per column before handling:
# review_text       1
# price             2
# rating            1
# is_recommended    0


# =====================================================================
# STEP B: NULL / NaN VALUE RESOLUTION (Before Split vs Inside Pipeline)
# =====================================================================
# Kyun: Null values (None / np.nan) ML models mein error ya NaN output dete hain.
# Rule: Target ('is_recommended') mein null ho toh row drop karte hain; features mein impute/fill karte hain.
df = df.dropna(subset=["is_recommended"]).copy()

# Yahan 'review_text' ke None ko empty string "" se fill kiya taaki text column clean rahe.
# Alternative: Agar bohot saare rows mein text missing ho toh un rows ko `dropna(subset=["review_text"])` se hata sakte hain.
df["review_text"] = df["review_text"].fillna("")
# Tentative Output (Step B):
# df still has 12 rows; `review_text` row 2 becomes "". `price` (2 NaNs) and `rating` (1 NaN) are handled in Step E's Pipeline.

# Numeric columns ('price', 'rating') ke liye:
# Hum unhe Pipeline ke andar `SimpleImputer(strategy="median")` se bharenge.
# Kyun median (mean ya dropna ke bajay): Outliers/skewed prices mein median zyada safe hota hai, aur test data ka median leak nahi hota.


# =====================================================================
# STEP C: NLP HELPER (NLTK & spaCy Usage Note)
# =====================================================================
# Kyun: TF-IDF khud tokenization aur lowercase kar leta hai, par kabhi-kabhi custom cleaning/lemmatization chahiye hoti hai.
# Note: First time run karte waqt NLTK resources (`stopwords`, `wordnet`) aur spaCy model (`en_core_web_sm`) download karne padte hain.
try:
    stop_words = set(stopwords.words("english"))
    lemmatizer = WordNetLemmatizer()
except LookupError:
    stop_words = set()
    lemmatizer = None

try:
    nlp_spacy = spacy.load("en_core_web_sm")  # Fast industrial NLP object
except OSError:
    nlp_spacy = None

def clean_text_basic(text: str) -> str:
    # Kyun: Extra spaces aur unwanted noise hatane ke liye; change kiya toh tokens ka format badal sakta hai.
    text = str(text).lower().strip()
    if lemmatizer and stop_words:
        tokens = [lemmatizer.lemmatize(w) for w in text.split() if w not in stop_words]
        return " ".join(tokens)
    return text

df["clean_review"] = df["review_text"].apply(clean_text_basic)
# Tentative Output (Step C):
# Adds `clean_review` column, e.g. "Awesome battery life and fast charging" -> "awesome battery life fast charging" (or lowercased if NLTK isn't downloaded).


# =====================================================================
# STEP D: TRAIN-TEST SPLIT
# =====================================================================
# Kyun: Model ki asli performance unseen data par check karne ke liye 80% train aur 20% test mein baanta.
# `stratify=y` use kiya taaki 0 aur 1 classes ka ratio train aur test dono mein same rahe (chhote dataset mein zaroori).
# `random_state=42` se har baar same split aayega; change kiya toh train/test rows aur accuracy score badal sakta hai.
X = df[["clean_review", "price", "rating"]]
y = df["is_recommended"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
# Tentative Output (Step D):
# X_train: (9, 3), X_test: (3, 3), y_train: (9,), y_test: (3,) -> 2 zeros and 1 one in y_test due to stratify=y.


# =====================================================================
# STEP E: FEATURE ENGINEERING (TF-IDF + NUMERIC) & RANDOM FOREST PIPELINE
# =====================================================================
# Kyun: `TfidfVectorizer` text ko numbers mein badalta hai (`ngram_range=(1, 2)` se single words + 2-word phrases jaise "not good" bhi capture hote hain).
# Change kiya: `max_features` badhane/ghatane se feature count aur overfitting risk badal/ghat sakta hai.
text_transformer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2), max_features=200)

# Numeric pipeline: pehle median se NaN bharega, phir scale karega.
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])

# ColumnTransformer: alag-alag columns par alag preprocessing laga kar ek saath jodta hai.
preprocessor = ColumnTransformer(transformers=[
    ("tfidf", text_transformer, "clean_review"),
    ("num", numeric_transformer, ["price", "rating"]),
])

# Final Model Pipeline: Preprocessing + Random Forest
# `n_estimators=100` -> 100 decision trees banayega; zyada trees = zyada stability, par thoda slow training.
# `class_weight="balanced"` -> imbalanced classes mein minority class ko extra weight deta hai.
rf_pipeline = Pipeline(steps=[
    ("prep", preprocessor),
    ("model", RandomForestClassifier(n_estimators=100, random_state=42, class_weight="balanced")),
])

# Train aur Predict
rf_pipeline.fit(X_train, y_train)
y_pred = rf_pipeline.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print(f"Test Accuracy: {acc:.2f}")
print("Classification Report:\n", classification_report(y_test, y_pred, zero_division=0))
# Tentative Output (Step E):
# Test Accuracy: 1.00 (or 0.67 if 1 of the 3 test rows is misclassified)
# Classification Report: precision/recall/f1-score for class 0 (support=2) and class 1 (support=1).


# =====================================================================
# STEP F: VISUALIZATION (Seaborn & Plotly) + STREAMLIT OUTPUT
# =====================================================================
# Seaborn example: numeric correlation/distribution check karne ke liye.
# Change kiya: `sns.heatmap` ke bajay `sns.boxplot` loge toh price vs recommendation ka spread dikhega.
sns_plot = sns.boxplot(data=df, x="is_recommended", y="price")
fig_sns = sns_plot.get_figure()

# Plotly example: interactive scatter chart jahan hover karne par price aur rating dikhti hai.
# Change kiya: `px.scatter` ke bajay `px.bar` loge toh counts/averages ka bar chart banega.
fig_plotly = px.scatter(
    df,
    x="price",
    y="rating",
    color=df["is_recommended"].astype(str),
    hover_data=["review_text"],
    title="Price vs Rating (Interactive Plotly)",
)

# Streamlit UI rendering (jab `streamlit run this_file.py` chalaoge tab browser mein dikhega)
st.title("Product Review Classifier & EDA Demo")
st.subheader("DataFrame Preview")
st.dataframe(df)  # Browser table mein DataFrame print karta hai

st.subheader("Plotly Interactive Chart")
st.plotly_chart(fig_plotly, use_container_width=True)  # Interactive chart browser mein render karta hai

st.subheader("Seaborn Boxplot")
st.pyplot(fig_sns)  # Matplotlib/Seaborn figure browser mein render karta hai

# Naye sample input par live prediction check
sample_new = pd.DataFrame({
    "clean_review": [clean_text_basic("Great battery and smooth display")],
    "price": [17500.0],
    "rating": [4.2],
})
print("New sample prediction (1=Yes, 0=No):", rf_pipeline.predict(sample_new)[0])
# Tentative Output (Step F):
# Browser UI (`streamlit run ml_code.py`) renders DataFrame table, Plotly scatter chart, and Seaborn boxplot.
# Console: New sample prediction (1=Yes, 0=No): 1