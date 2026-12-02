
import re
import nltk
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from collections import Counter
from nltk import bigrams
from nltk.tokenize import RegexpTokenizer, word_tokenize
from nltk.stem import PorterStemmer, LancasterStemmer
from nltk.stem import RegexpStemmer, WordNetLemmatizer
from nltk.corpus import wordnet

for resource in ['punkt', 'punkt_tab', 'stopwords', 'wordnet',
                 'omw-1.4', 'averaged_perceptron_tagger_eng']:
    nltk.download(resource, quiet=True)

print("\nQUESTION 1\n")

def normalize(result):
    aliases = {
        "sentences": ["sentences", "sents"],
        "tokens": ["tokens", "all_tokens", "words"],
        "punctuation": ["punctuation_tokens", "punct_tokens", "punctuation", "punct"],
        "stopwords": ["stopwords", "stopword_tokens", "stop_tokens", "stops"],
        "final": ["final_tokens", "filtered_tokens", "clean_tokens", "final"]
    }

    output = {}

    for key, names in aliases.items():
        for name in names:
            if name in result:
                output[key] = result[name]
                break
        else:
            raise KeyError(f"Check starter fields: {result.keys()}")

    return output

raw_tickets = [
    t if isinstance(t, str) else t["text"]
    for t in tickets
]

processed = [
    normalize(process_ticket(t))
    for t in raw_tickets
]

rows = []

for i, p in enumerate(processed):
    rows.append({
        "Ticket": i + 1,
        "Sentences": len(p["sentences"]),
        "Tokens": len(p["tokens"]),
        "Punctuation": len(p["punctuation"]),
        "Stopwords": len(p["stopwords"]),
        "Unique Tokens": len(set(p["tokens"])),
        "Final Tokens": len(p["final"])
    })

df = pd.DataFrame(rows)

total = df.select_dtypes(include="number").sum().to_dict()
total["Ticket"] = "Total"
total["Unique Tokens"] = len(set(
    word for p in processed for word in p["tokens"]
))

df = pd.concat([df, pd.DataFrame([total])], ignore_index=True)

display(df)

p = processed[0]

print("Selected Ticket:", raw_tickets[0])
print("Tokens:", p["tokens"])
print("Punctuation:", p["punctuation"])
print("Stopwords:", p["stopwords"])
print("Final Tokens:", p["final"])


print("\nQUESTION 2\n")

email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

url_pattern = r"(?:https?://|www\.)[^\s<>]+(?<![.,!?;:)])"

phone_pattern = r"(?<!\w)(?:\+\d{1,3}[-.\s]?)?(?:\(\d{3}\)|\d{3})[-.\s]?\d{3}[-.\s]?\d{4}(?!\w)|(?<!\w)\d{5}[-\s]\d{5}(?!\w)"

for text in raw_tickets + list(TEST_LINES):

    print("\nOriginal Text:", text)

    print("Long Words:",
          re.findall(r"\b[A-Za-z]{6,}\b", text))

    print("Numbers:",
          re.findall(r"\d+(?:\.\d+)*", text))

    print("Capitalized Words:",
          re.findall(r"\b[A-Z][A-Za-z]*\b", text))

    print("Words Beginning with Vowels:",
          re.findall(r"\b[AEIOUaeiou][A-Za-z]*\b", text))

    replaced = re.sub(url_pattern, "<URL>", text)
    replaced = re.sub(email_pattern, "<EMAIL>", replaced)
    replaced = re.sub(phone_pattern, "<PHONE>", replaced)

    print("Replaced Text:", replaced)


print("\nQUESTION 3\n")

pattern = (
    url_pattern + "|"
    + email_pattern + "|"
    + phone_pattern + "|"
    + r"\d+(?:\.\d+)*|"
    + r"[A-Za-z]+(?:['’-][A-Za-z]+)*|"
    + r"\w+|[^\w\s]"
)

tokenizer = RegexpTokenizer(pattern)

def my_tokenize(text):
    return tokenizer.tokenize(text)

for text in list(TEST_LINES) + raw_tickets:

    print("\nOriginal Text:", text)
    print("Custom Tokens:", my_tokenize(text))
    print("NLTK Tokens:", word_tokenize(text))

print("\nDifferences:")
print("1. Custom tokenizer preserves contractions.")
print("2. Custom tokenizer preserves email addresses.")
print("3. Custom tokenizer preserves complete URLs and phone numbers.")


print("\nQUESTION 4\n")

porter = PorterStemmer()
lancaster = LancasterStemmer()
lemmatizer = WordNetLemmatizer()

unique_words = sorted(set(
    word for p in processed for word in p["final"]
))

suffixes = ["ing", "ed", "ly", "es", "s",
            "tion", "ment", "er"]

selected_suffix = None

for suffix in suffixes:

    examples = [
        word for word in unique_words
        if word.lower().endswith(suffix)
        and len(word) > len(suffix) + 2
    ]

    if len(examples) >= 2:
        selected_suffix = suffix
        break

if selected_suffix is None:
    raise ValueError("Select a suitable suffix from the dataset.")

regexp = RegexpStemmer(
    selected_suffix + "$",
    min=len(selected_suffix) + 3
)

print("Selected Suffix:", selected_suffix)
print("Example Words:", examples[:2])
print("Justification: Both words contain the selected suffix.")

def get_pos(tag):

    if tag.startswith("J"):
        return wordnet.ADJ

    elif tag.startswith("V"):
        return wordnet.VERB

    elif tag.startswith("R"):
        return wordnet.ADV

    else:
        return wordnet.NOUN

rows = []

for p in processed:

    tagged_words = nltk.pos_tag(p["final"])

    for word, tag in tagged_words:

        a = porter.stem(word)
        b = lancaster.stem(word)
        c = regexp.stem(word)
        d = lemmatizer.lemmatize(word, get_pos(tag))

        if len({a, b, c, d}) > 1:
            rows.append([word, tag, a, b, c, d])

df4 = pd.DataFrame(rows, columns=[
    "Original Word",
    "POS",
    "Porter",
    "Lancaster",
    "Regexp",
    "Lemmatization"
])

df4 = df4.drop_duplicates().reset_index(drop=True)

display(df4)


print("\nQUESTION 5\n")

S1 = [
    word
    for p in processed
    for word in p["tokens"]
]

S2 = [
    word
    for p in processed
    for word in p["tokens"]
    if word not in p["punctuation"]
]

S3 = [
    word
    for p in processed
    for word in p["final"]
]

S4 = [porter.stem(word) for word in S3]

corpus = {
    "S1": S1,
    "S2": S2,
    "S3": S3,
    "S4": S4
}

rows = []

for name, tokens in corpus.items():

    total = len(tokens)
    unique = len(set(tokens))
    ttr = unique / total if total else 0

    rows.append([name, total, unique, ttr])

df5 = pd.DataFrame(rows, columns=[
    "Corpus",
    "Total Tokens",
    "Unique Tokens",
    "TTR"
])

display(df5)

print("Top 10 Words of S1:")
print(Counter(S1).most_common(10))

print("\nTop 10 Words of S3:")
print(Counter(S3).most_common(10))

frequency = sorted(Counter(S3).values(), reverse=True)

rank = np.arange(1, len(frequency) + 1)

plt.plot(np.log(rank), np.log(frequency), marker="o")
plt.xlabel("Log Rank")
plt.ylabel("Log Frequency")
plt.title("Log Rank vs Log Frequency")
plt.grid()
plt.show()

bigrams_s1 = Counter(
    pair
    for p in processed
    for pair in bigrams(p["tokens"])
)

bigrams_s3 = Counter(
    pair
    for p in processed
    for pair in bigrams(p["final"])
)

print("Top 5 Bigrams of S1:")
print(bigrams_s1.most_common(5))

print("Top 5 Bigrams of S3:")
print(bigrams_s3.most_common(5))


print("\nQUESTION 6\n")

print("A. Change in TTR:")

display(df5)

print("Removing punctuation and stopwords changes the total and unique token counts.")

print("Stemming combines different forms of words into common stems, reducing vocabulary size.")

print("\nB. Tokenization Difference:")

for text in raw_tickets + list(TEST_LINES):

    custom = my_tokenize(text)
    standard = word_tokenize(text)

    if custom != standard:

        print("Text:", text)
        print("Custom:", custom)
        print("NLTK:", standard)

        break

print("Custom tokenization preserves structured expressions that NLTK may split.")

print("\nC. Undesirable Stemming:")

undesirable = df4[
    (df4["Porter"] != df4["Lemmatization"])
    & (df4["Porter"] != df4["Original Word"])
]

if not undesirable.empty:

    row = undesirable.iloc[0]

    print("Original:", row["Original Word"])
    print("Stem:", row["Porter"])
    print("Lemma:", row["Lemmatization"])

print("Stemming can produce incomplete words.")

print("\nD. POS-aware Lemmatization:")

if not undesirable.empty:

    print("Original:", row["Original Word"])
    print("POS:", row["POS"])
    print("Lemma:", row["Lemmatization"])
    print("Stem:", row["Porter"])

print("POS-aware lemmatization uses grammatical information to preserve meaningful base words.")
