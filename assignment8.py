
import re
import nltk
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf

from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk import FreqDist
from nltk.stem import PorterStemmer, WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from textblob import TextBlob
from wordcloud import WordCloud
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, Embedding, LSTM, Dense
from tensorflow.keras.utils import to_categorical

for resource in ['punkt', 'punkt_tab', 'stopwords',
                 'wordnet', 'omw-1.4']:
    nltk.download(resource, quiet=True)

stop_words = set(stopwords.words("english"))


print("\nQUESTION 1\n")

paragraph = """Technology is transforming the way people live and work.
Artificial intelligence helps developers build intelligent applications.
Modern computers can process large amounts of information quickly.
Machine learning systems are improving through continuous training.
Technology isn't limited to computers because it also supports healthcare and education.
I enjoy exploring new technologies and developing useful software."""

lower_text = paragraph.lower()

clean_text = re.sub(r"[^\w\s]", "", lower_text)

words = word_tokenize(clean_text)

sentences = sent_tokenize(paragraph)

print("Original Paragraph:", paragraph)

print("\nLowercase Text:", lower_text)

print("\nCleaned Text:", clean_text)

print("\nWord Tokens:", words)

print("\nSentence Tokens:", sentences)

print("\nUsing split():", paragraph.lower().split())

print("\nUsing word_tokenize():",
      word_tokenize(paragraph.lower()))

print("\nsplit() separates words using whitespace.")

print("word_tokenize() handles punctuation and contractions.")

filtered_words = [
    word for word in words
    if word not in stop_words
]

print("\nWords without Stopwords:", filtered_words)

frequency = FreqDist(filtered_words)

print("\nFrequency Distribution:",
      frequency.most_common())

frequency.plot(10, cumulative=False)
plt.show()


print("\nQUESTION 2\n")

words = re.findall(r"\b[A-Za-z]+\b", paragraph.lower())

print("Alphabetic Words:", words)

filtered_words = [
    word for word in words
    if word not in stop_words
]

print("\nWithout Stopwords:", filtered_words)

porter = PorterStemmer()

lemmatizer = WordNetLemmatizer()

stemmed = [
    porter.stem(word)
    for word in filtered_words
]

lemmatized = [
    lemmatizer.lemmatize(word)
    for word in filtered_words
]

print("\nStemmed Words:", stemmed)

print("\nLemmatized Words:", lemmatized)

df = pd.DataFrame({
    "Original Word": filtered_words,
    "Stemming": stemmed,
    "Lemmatization": lemmatized
})

display(df)

print("Stemming is preferred for fast text processing and vocabulary reduction.")

print("Lemmatization is preferred when meaningful dictionary words are required.")


print("\nQUESTION 3\n")

texts = [
    "Artificial intelligence improves healthcare through intelligent medical diagnosis.",
    "Cloud computing provides scalable storage and computing services.",
    "Cybersecurity protects computer networks from malicious attacks."
]

count_vectorizer = CountVectorizer()

bow = count_vectorizer.fit_transform(texts)

bow_df = pd.DataFrame(
    bow.toarray(),
    columns=count_vectorizer.get_feature_names_out(),
    index=["Text 1", "Text 2", "Text 3"]
)

print("Bag of Words Representation:")

display(bow_df)

tfidf_vectorizer = TfidfVectorizer(stop_words="english")

tfidf = tfidf_vectorizer.fit_transform(texts)

features = tfidf_vectorizer.get_feature_names_out()

tfidf_df = pd.DataFrame(
    tfidf.toarray(),
    columns=features,
    index=["Text 1", "Text 2", "Text 3"]
)

print("\nTF-IDF Representation:")

display(tfidf_df)

for i in range(len(texts)):

    scores = tfidf.toarray()[i]

    top_indices = scores.argsort()[-3:][::-1]

    print("\nTop 3 Keywords of Text", i + 1)

    keywords = []

    for index in top_indices:

        print(features[index], ":", round(scores[index], 4))

        keywords.append(features[index])

    print("Interpretation: The important terms are",
          ", ".join(keywords))


print("\nQUESTION 4\n")

text1 = """Artificial intelligence enables computers to perform intelligent tasks.
AI systems learn patterns from large amounts of data.
Machine learning improves prediction and decision making.
AI technology supports automation in modern businesses.
It is widely used in healthcare and security."""

text2 = """Blockchain technology stores data in distributed networks.
It provides secure and transparent digital transactions.
Blockchain uses cryptography to protect information.
Businesses use blockchain to improve data security.
It reduces dependency on centralized systems."""

def preprocess(text):

    text = text.lower()

    text = re.sub(r"[^a-z\s]", "", text)

    tokens = word_tokenize(text)

    return [
        word for word in tokens
        if word not in stop_words
    ]

tokens1 = preprocess(text1)

tokens2 = preprocess(text2)

print("Tokens of Text 1:", tokens1)

print("\nTokens of Text 2:", tokens2)

set1 = set(tokens1)

set2 = set(tokens2)

intersection = set1.intersection(set2)

union = set1.union(set2)

jaccard = len(intersection) / len(union)

print("\nCommon Words:", intersection)

print("Jaccard Similarity:", round(jaccard, 4))

documents = [
    " ".join(tokens1),
    " ".join(tokens2)
]

vectorizer = TfidfVectorizer()

matrix = vectorizer.fit_transform(documents)

cosine = cosine_similarity(
    matrix[0:1], matrix[1:2]
)[0][0]

print("Cosine Similarity:", round(cosine, 4))

print("\nJaccard similarity measures common unique words.")

print("Cosine similarity measures similarity using weighted word vectors.")

print("Cosine similarity provides better insights here because it considers word importance and frequency.")


print("\nQUESTION 5\n")

reviews = [
    "This laptop is amazing and provides excellent performance.",
    "The battery life is terrible and the product is disappointing.",
    "The laptop has a keyboard and a display.",
    "I love the fast processor and beautiful design.",
    "The customer service was poor and extremely frustrating."
]

results = []

positive_reviews = []

for review in reviews:

    analysis = TextBlob(review)

    polarity = analysis.sentiment.polarity

    subjectivity = analysis.sentiment.subjectivity

    if polarity > 0:

        sentiment = "Positive"

        positive_reviews.append(review)

    elif polarity < 0:

        sentiment = "Negative"

    else:

        sentiment = "Neutral"

    results.append([
        review,
        round(polarity, 4),
        round(subjectivity, 4),
        sentiment
    ])

df = pd.DataFrame(results, columns=[
    "Review",
    "Polarity",
    "Subjectivity",
    "Sentiment"
])

display(df)

positive_text = " ".join(positive_reviews)

wordcloud = WordCloud(
    width=800,
    height=400,
    background_color="white"
).generate(positive_text)

plt.figure(figsize=(10, 5))

plt.imshow(wordcloud, interpolation="bilinear")

plt.axis("off")

plt.title("Word Cloud of Positive Reviews")

plt.show()


print("\nQUESTION 6\n")

tf.keras.utils.set_random_seed(42)

text = """Technology plays an important role in modern society.
Technology helps people communicate and share information.
Artificial intelligence allows computers to learn from data.
Machine learning helps systems make intelligent decisions.
Software developers create applications to solve real problems.
Cloud computing provides flexible access to digital resources.
Cybersecurity protects sensitive information from online threats.
Modern technology improves education and healthcare services.
People use computers to complete tasks more efficiently.
Continuous learning helps developers understand emerging technologies.
Innovation encourages businesses to develop better products.
Technology creates new opportunities for students and professionals.
The future of technology depends on creativity and responsible innovation."""

tokenizer = Tokenizer()

tokenizer.fit_on_texts([text])

total_words = len(tokenizer.word_index) + 1

print("Total Words:", total_words)

input_sequences = []

for line in text.split("\n"):

    token_list = tokenizer.texts_to_sequences([line])[0]

    for i in range(1, len(token_list)):

        sequence = token_list[:i + 1]

        input_sequences.append(sequence)

max_length = max(
    len(sequence) for sequence in input_sequences
)

input_sequences = np.array(
    pad_sequences(
        input_sequences,
        maxlen=max_length,
        padding="pre"
    )
)

X = input_sequences[:, :-1]

y = input_sequences[:, -1]

y = to_categorical(y, num_classes=total_words)

model = Sequential([
    Input(shape=(max_length - 1,)),
    Embedding(total_words, 64),
    LSTM(100),
    Dense(total_words, activation="softmax")
])

model.compile(
    loss="categorical_crossentropy",
    optimizer="adam",
    metrics=["accuracy"]
)

model.summary()

model.fit(
    X,
    y,
    epochs=100,
    verbose=0
)

def generate_text(seed_text, next_words):

    for _ in range(next_words):

        token_list = tokenizer.texts_to_sequences(
            [seed_text]
        )[0]

        token_list = pad_sequences(
            [token_list],
            maxlen=max_length - 1,
            padding="pre",
            truncating="pre"
        )

        predicted = model.predict(
            token_list,
            verbose=0
        )[0]

        predicted[0] = 0

        predicted_index = np.argmax(predicted)

        output_word = tokenizer.index_word.get(
            predicted_index, ""
        )

        if not output_word:
            break

        seed_text += " " + output_word

    return seed_text

print("\nGenerated Text:\n")

print(generate_text("technology", 10))

print(generate_text("artificial", 10))

print(generate_text("machine", 10))
