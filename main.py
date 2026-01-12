import nltk
import re
import string  
# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

#Input text
text = ("My name is Khanh Linh, you can call me Ros or Otter. "
 " I live at 16 Dang Van Lanh Street, Phan Thiet City, Viet Nam."
 "You also can connect via email at: phamngockhanhlinh091205@gmail.com.")
print("Original Text:\n", text)
print("-" * 50)

#Tokenization
tokens = word_tokenize(text)
print("Tokens:\n", tokens)
print("-" * 50)

#Lowercasing
lower_tokens = [token.lower() for token in tokens]
print("Lowercased Tokens:\n", lower_tokens)
print("-" * 50)

#Stopword Removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lower_tokens if token not in stop_words]
print("Tokens after Stopword Removal:\n", filtered_tokens)
print("-" * 50)

#Punctuation Removal
Punctuation_table = str.maketrans('', '', string.punctuation)
punctuation_free_tokens = [token.translate(Punctuation_table) for token in filtered_tokens if token.translate(Punctuation_table)]
print("punctuation-free Tokens:\n", punctuation_free_tokens)
print("-" * 50)

#Stemming
stemmer = PorterStemmer()
stemmed_tokens = [stemmer.stem(token) for token in punctuation_free_tokens]
print("Stemmed Tokens:\n", stemmed_tokens)
print("-" * 50)

#Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(token) for token in punctuation_free_tokens]
print("Lemmatized Tokens:\n", lemmatized_tokens)
print("-" * 50)

#Text Normalization Function
def normalize_text(input_text):
    # Tokenization
    tokens = word_tokenize(input_text)
    # Lowercasing
    lower_tokens = [token.lower() for token in tokens]
    # Stopword Removal
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [token for token in lower_tokens if token not in stop_words]
    # Punctuation Removal
    Punctuation_table = str.maketrans('', '', string.punctuation)
    punctuation_free_tokens = [token.translate(Punctuation_table) for token in filtered_tokens if token.translate(Punctuation_table)]
    # Lemmatization
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(token) for token in punctuation_free_tokens]
    
    return lemmatized_tokens


