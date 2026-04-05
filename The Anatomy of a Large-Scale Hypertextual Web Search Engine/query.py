import json
from nltk.tokenize import word_tokenize
from nltk.stem import SnowballStemmer
# from nltk.corpus import stopwords
import os

stemmer = SnowballStemmer("english")
stop_words = {
    'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", "you've", "you'll", "you'd",
    'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself',
    'it', "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom',
    'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has',
    'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until',
    'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 'during', 'before', 'after',
    'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then',
    'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other',
    'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just',
    'don', "don't", 'should', "should've", 'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn',
    "couldn't", 'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't",
    'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't", 'wasn',
    "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't"
}
additional_stop_words = ['@', '.', ',', '”', '\'', '“', ';', ':', '-', "and"]
stop_words.update(additional_stop_words)

def clean_query(query):
    words = word_tokenize(query)
    stemmed_words = [stemmer.stem(word) for word in words]
    filtered_stem_words = [word.lower() for word in stemmed_words if word not in stop_words and word.isalnum()]
    return filtered_stem_words

def get_barrel(char):
    if 'a' <= char <= 'z':
        return f'barrel_{ord(char) - ord("a")}'
    elif '0' <= char <= '9':
        return 'numeric_barrel'
    else:
        return 'other_barrel'

def search_inverted_indices(query, inverted_index_directory):
    # Initialize a set to store common URLs
    common_urls = set()

    for word in query:
        # Determine the barrel for the word based on the first character
        first_char = word[0].lower() if word else None
        barrel = get_barrel(first_char)

        # Load the inverted index only if the barrel is relevant
        if barrel != 'other_barrel':
            inverted_index_path = os.path.join(inverted_index_directory, f'inverted_index_{barrel}.json')
            with open(inverted_index_path, 'r') as json_file:
                inverted_index = json.load(json_file)

                # Check if the word is in the inverted index
                if word in inverted_index:
                    word_info = inverted_index[word]
                    # Extract URLs for the current word
                    urls = {entry['url'] for entry in word_info}
                    # If common_urls is empty, set it to the current URLs, else take the intersection
                    common_urls = common_urls.intersection(urls) if common_urls else urls

    return list(common_urls)

# Example usage
inverted_index_directory = r'E:\salmandsa\invertedindexdirectory'
query =input("Enter the query: ")
cleaned_query = clean_query(query)
result_urls = search_inverted_indices(cleaned_query, inverted_index_directory)
print("\n".join(result_urls))

