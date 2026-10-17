import re
import nltk
import numpy as np
import matplotlib.pyplot as plt

from collections import Counter
from nltk.corpus import stopwords, wordnet
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from textblob import TextBlob
from wordcloud import WordCloud

from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense
from tensorflow.keras.utils import to_categorical


# Download required NLTK datasets
for resource in [
    "punkt", "punkt_tab", "stopwords", "wordnet", "omw-1.4"
]:
    nltk.download(resource, quiet=True)

stop_words = set(stopwords.words("english"))


# ============================================================
# Q1. TEXT PREPROCESSING AND WORD FREQUENCY
# ============================================================

print("\n========== Q1: TEXT PREPROCESSING ==========")

paragraph = """
Technology has changed the way people learn and communicate.
Artificial intelligence helps computers solve complex problems.
Students use digital tools to explore new ideas and share knowledge.
Online learning makes education accessible to people around the world.
However, excessive screen time can affect health and concentration.
Responsible use of technology can create a smarter and better future.
"""

print("\nOriginal Paragraph:\n", paragraph)

# Convert to lowercase and remove punctuation
clean_text = re.sub(r"[^\w\s]", "", paragraph.lower())
clean_text = re.sub(r"_", "", clean_text)
clean_text = re.sub(r"\s+", " ", clean_text).strip()

print("\nLowercase Text Without Punctuation:\n", clean_text)

# Sentence tokenization
sentences = sent_tokenize(paragraph)

print("\nSentence Tokenization:")
for sentence in sentences:
    print(sentence)

# Compare split() and word_tokenize()
split_words = clean_text.split()
nltk_words = word_tokenize(paragraph.lower())

print("\nPython split() Tokens:\n", split_words)
print("\nNLTK word_tokenize() Tokens:\n", nltk_words)

print("\nNumber of split() tokens:", len(split_words))
print("Number of NLTK tokens:", len(nltk_words))

print(
    "\nsplit() separates text at whitespace. "
    "word_tokenize() also handles punctuation as separate tokens."
)

# Remove stopwords
words = re.findall(r"\b[a-z]+\b", clean_text)
filtered_words = [w for w in words if w not in stop_words]

print("\nWords After Stopword Removal:\n", filtered_words)

# Word frequency distribution
frequency = Counter(filtered_words)

print("\nWord Frequency Distribution:")
for word, count in frequency.most_common():
    print(word, ":", count)

plt.figure(figsize=(10, 5))
plt.bar(frequency.keys(), frequency.values(), color="skyblue")
plt.title("Q1: Word Frequency Distribution")
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ============================================================
# Q2. REGEX, STEMMING AND LEMMATIZATION
# ============================================================

print("\n========== Q2: STEMMING AND LEMMATIZATION ==========")

# Extract alphabet-only words
alphabet_words = re.findall(r"\b[a-zA-Z]+\b", paragraph.lower())

print("\nAlphabet-Only Words:\n", alphabet_words)

# Remove stopwords
filtered_words_q2 = [
    w for w in alphabet_words if w not in stop_words
]

print("\nAfter Stopword Removal:\n", filtered_words_q2)

# Porter stemming
stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(w) for w in filtered_words_q2]

print("\nStemmed Words:\n", stemmed_words)

# WordNet lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_words = [
    lemmatizer.lemmatize(w) for w in filtered_words_q2
]

print("\nLemmatized Words:\n", lemmatized_words)

print("\nComparison:")
for original, stem, lemma in zip(
    filtered_words_q2, stemmed_words, lemmatized_words
):
    print(f"{original:20} Stem: {stem:15} Lemma: {lemma}")

print(
    "\nStemming removes word endings and can produce non-dictionary "
    "forms. Lemmatization produces dictionary forms and generally "
    "preserves meaning better. Stemming is useful for speed, while "
    "lemmatization is preferable when meaningful words are important."
)


# ============================================================
# Q3. BAG OF WORDS AND TF-IDF
# ============================================================

print("\n========== Q3: BAG OF WORDS AND TF-IDF ==========")

texts = [
    "Smartphones make communication fast and convenient.",
    "Electric cars reduce pollution and save energy.",
    "Artificial intelligence helps computers learn and solve problems."
]

for i, text in enumerate(texts, 1):
    print(f"Text {i}: {text}")

# Bag of Words
count_vectorizer = CountVectorizer(stop_words="english")
bow_matrix = count_vectorizer.fit_transform(texts)

print("\nBag of Words Vocabulary:")
print(count_vectorizer.get_feature_names_out())

print("\nBag of Words Matrix:")
print(bow_matrix.toarray())

# TF-IDF
tfidf_vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf_vectorizer.fit_transform(texts)

feature_names = tfidf_vectorizer.get_feature_names_out()

print("\nTF-IDF Matrix:")
print(np.round(tfidf_matrix.toarray(), 3))

# Top 3 keywords per text
print("\nTop 3 TF-IDF Keywords:")

for i, text in enumerate(texts):
    scores = tfidf_matrix[i].toarray().flatten()
    top_indices = scores.argsort()[::-1]

    print(f"\nText {i + 1}: {text}")

    count = 0
    for index in top_indices:
        if scores[index] > 0:
            print(f"{feature_names[index]}: {scores[index]:.3f}")
            count += 1
            if count == 3:
                break

print(
    "\nInterpretation: Bag of Words counts word occurrences. "
    "TF-IDF gives greater weight to informative words that are "
    "relatively distinctive across the document collection."
)


# ============================================================
# Q4. JACCARD AND COSINE SIMILARITY
# ============================================================

print("\n========== Q4: TEXT SIMILARITY ==========")

text_ai = """
Artificial intelligence enables machines to learn from data.
AI systems recognize patterns and make predictions.
Machine learning is an important part of artificial intelligence.
AI is used in healthcare, education, and transportation.
Intelligent systems can automate repetitive tasks.
"""

text_blockchain = """
Blockchain stores information in connected digital blocks.
Each block contains data linked to the previous block.
Blockchain supports transparent and secure transactions.
Cryptocurrency is one application of blockchain technology.
Distributed networks help maintain a shared digital ledger.
"""

# Preprocessing and tokenization
def preprocess_and_tokenize(text):
    text = text.lower()
    tokens = re.findall(r"\b[a-z]+\b", text)
    return [w for w in tokens if w not in stop_words]


tokens_ai = preprocess_and_tokenize(text_ai)
tokens_blockchain = preprocess_and_tokenize(text_blockchain)

print("\nAI Tokens:\n", tokens_ai)
print("\nBlockchain Tokens:\n", tokens_blockchain)

# Jaccard similarity
set_ai = set(tokens_ai)
set_blockchain = set(tokens_blockchain)

intersection = set_ai.intersection(set_blockchain)
union = set_ai.union(set_blockchain)

jaccard = len(intersection) / len(union) if union else 0

print("\nCommon Words:", intersection)
print("Jaccard Similarity:", round(jaccard, 4))

# TF-IDF cosine similarity
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_texts = vectorizer.fit_transform([text_ai, text_blockchain])

cosine = cosine_similarity(
    tfidf_texts[0:1], tfidf_texts[1:2]
)[0][0]

print("Cosine Similarity:", round(float(cosine), 4))

print(
    "\nAnalysis: Jaccard measures overlap between unique words. "
    "Cosine similarity compares TF-IDF vectors and accounts for "
    "word importance. Both metrics measure lexical similarity, "
    "not complete semantic understanding."
)


# ============================================================
# Q5. SENTIMENT ANALYSIS AND WORD CLOUD
# ============================================================

print("\n========== Q5: SENTIMENT ANALYSIS ==========")

reviews = [
    "This phone is amazing, fast, and easy to use.",
    "The camera quality is excellent and the battery lasts long.",
    "I absolutely love this product and recommend it to everyone.",
    "The phone is terrible and the battery drains very quickly.",
    "The screen broke easily and customer service was disappointing.",
    "This is the worst purchase I have ever made.",
    "The package arrived today.",
    "The phone has a screen and a charging cable.",
    "The product is available in three different colors."
]

positive_reviews = []
negative_reviews = []
neutral_reviews = []

for review in reviews:
    blob = TextBlob(review)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.1:
        sentiment = "Positive"
        positive_reviews.append(review)
    elif polarity < -0.1:
        sentiment = "Negative"
        negative_reviews.append(review)
    else:
        sentiment = "Neutral"
        neutral_reviews.append(review)

    print("\nReview:", review)
    print("Polarity:", round(polarity, 3))
    print("Subjectivity:", round(subjectivity, 3))
    print("Sentiment:", sentiment)

print("\nTotal Positive Reviews:", len(positive_reviews))
print("Total Negative Reviews:", len(negative_reviews))
print("Total Neutral Reviews:", len(neutral_reviews))

# Word cloud of positive reviews
if positive_reviews:
    positive_text = " ".join(positive_reviews)

    wordcloud = WordCloud(
        width=1000,
        height=500,
        background_color="white",
        stopwords=stop_words,
        colormap="viridis"
    ).generate(positive_text)

    plt.figure(figsize=(12, 6))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Word Cloud of Positive Reviews")
    plt.show()

print(
    "\nInterpretation: Polarity ranges from -1 (negative) to +1 "
    "(positive). Subjectivity ranges from 0 (objective) to 1 "
    "(subjective). Threshold-based classifications may not capture "
    "sarcasm or context."
)


# ============================================================
# Q6. LSTM TEXT GENERATION
# ============================================================

print("\n========== Q6: LSTM TEXT GENERATION ==========")

training_text = """
Technology continues to change the way people live and work.
Computers help people solve problems and discover new ideas.
Artificial intelligence allows machines to learn from examples.
Students use technology to study science mathematics and language.
Digital tools make learning more flexible and accessible.
People can share knowledge through online platforms and educational
websites. Technology also helps doctors study diseases and improve
healthcare. Engineers design intelligent systems for transport,
communication and manufacturing. However technology should be used
responsibly. People need to protect their privacy and verify digital
information. Good education helps everyone understand new tools.
When people combine creativity knowledge and technology they can
develop useful solutions for the future.
"""

# Tokenization using Keras Tokenizer
tokenizer = Tokenizer(
    filters='!"#$%&()*+,-./:;<=>?@[\\]^_`{|}~\t\n',
    lower=True,
    oov_token="<OOV>"
)

tokenizer.fit_on_texts([training_text])
total_words = len(tokenizer.word_index) + 1

print("\nVocabulary Size:", total_words)

# Create input sequences
sequences = []

for line in training_text.strip().split("\n"):
    line = line.strip()

    if line:
        token_list = tokenizer.texts_to_sequences([line])[0]

        for i in range(2, len(token_list) + 1):
            sequences.append(token_list[:i])

max_sequence_len = max(len(seq) for seq in sequences)

padded_sequences = pad_sequences(
    sequences,
    maxlen=max_sequence_len,
    padding="pre"
)

X = padded_sequences[:, :-1]
y = padded_sequences[:, -1]

# One-hot encode target words
y = to_categorical(y, num_classes=total_words)

print("Input Shape:", X.shape)
print("Target Shape:", y.shape)

# Build LSTM model
model = Sequential([
    Embedding(
        input_dim=total_words,
        output_dim=64
    ),
    LSTM(100),
    Dense(total_words, activation="softmax")
])

model.compile(
    loss="categorical_crossentropy",
    optimizer="adam",
    metrics=["accuracy"]
)

model.summary()

# Train the model
print("\nTraining LSTM Model...")

history = model.fit(
    X,
    y,
    epochs=100,
    batch_size=8,
    verbose=1
)

print("\nTraining Completed!")

# Plot training loss
plt.figure(figsize=(8, 4))
plt.plot(history.history["loss"], color="purple")
plt.title("LSTM Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.tight_layout()
plt.show()


# Generate text from a seed word
def generate_text(seed_text, next_words=12):
    generated_text = seed_text.lower().strip()

    for _ in range(next_words):
        token_list = tokenizer.texts_to_sequences(
            [generated_text]
        )[0]

        token_list = pad_sequences(
            [token_list],
            maxlen=max_sequence_len - 1,
            padding="pre",
            truncating="pre"
        )

        predictions = model.predict(token_list, verbose=0)[0]
        predicted_index = int(np.argmax(predictions))

        if predicted_index == 0:
            break

        output_word = tokenizer.index_word.get(predicted_index)

        if output_word is None or output_word == "<OOV>":
            break

        generated_text += " " + output_word

    return generated_text


seed_word = "technology"

print("\nGenerated Text:")

for i in range(3):
    print(f"Line {i + 1}: {generate_text(seed_word, 12)}")


print("\n========== ALL QUESTIONS COMPLETED ==========")