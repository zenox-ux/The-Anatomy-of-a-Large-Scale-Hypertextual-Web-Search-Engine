# import json
# from nltk.tokenize import word_tokenize
# from nltk.stem import SnowballStemmer
# import timeit
# import hashlib
# import os
# import math

# stopwords = {
#     'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", "you've", "you'll", "you'd",
#     'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself',
#     'it', "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom',
#     'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has',
#     'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until',
#     'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 'during', 'before', 'after',
#     'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then',
#     'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other',
#     'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just',
#     'don', "don't", 'should', "should've", 'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn',
#     "couldn't", 'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't",
#     'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't", 'wasn',
#     "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't"
# }
# stemmer = SnowballStemmer("english")
# stop_words = stopwords
# additional_stop_words = ['@', '.', ',', '”', '\'', '“', ';', ':', '-', "and"]
# stop_words.update(additional_stop_words)


# def clean_query(query):
#     words = word_tokenize(query)
#     stemmed_words = [stemmer.stem(word) for word in words]
#     filtered_stem_words = [word.lower() for word in stemmed_words if word not in stop_words and word.isalnum()]
#     cleaned_query = ' '.join(filtered_stem_words)
#     return cleaned_query


# def hash_to_barrel(word):
#     hash_object = hashlib.sha256(word.encode())
#     hash_value = int(hash_object.hexdigest(), 16)
#     return f'barrel_{hash_value % 4000}'


# def calculate_tf_idf(inverted_index_directory, query):
#     # ... (your existing code)

#     return sorted_urls


# def get_positions(inverted_index_directory, query):
#     positions = []
#     for word in query.split():
#         barrel = hash_to_barrel(word)

#         if barrel != 'other_barrel':
#             inverted_index_path = os.path.join(inverted_index_directory, f'inverted_index_{barrel}.json')
#             with open(inverted_index_path, 'r') as json_file:
#                 inverted_index = json.load(json_file)

#         if word in inverted_index:
#             word_positions = [entry['p'] for entry in inverted_index[word]]
#             positions.extend(word_positions)

#     return sorted(positions, key=lambda x: (x[0], x[1]))


# def calculate_position_score(sorted_positions, window_size):
#     position_score = 0
#     for i in range(len(sorted_positions) - window_size + 1):
#         window_positions = [pos[1] for pos in sorted_positions[i:i + window_size]]
#         if all(pos + 1 == next_pos for pos, next_pos in zip(window_positions, window_positions[1:])):
#             position_score += 1

#     return position_score


# def combine_scores(tf_idf_score, position_score):
#     # You can adjust the weights based on your preference
#     tf_idf_weight = 0.7
#     position_weight = 0.3

#     combined_score = tf_idf_weight * tf_idf_score + position_weight * position_score
#     return combined_score


# def rank_documents(query, inverted_index_directory):
#     sorted_positions = get_positions(inverted_index_directory, query)
#     window_size = len(query.split())
#     position_score = calculate_position_score(sorted_positions, window_size)

#     result = calculate_tf_idf(inverted_index_directory, query)
#     ranked_documents = []

#     for url, tf_idf_score in result:
#         combined_score = combine_scores(tf_idf_score, position_score)
#         ranked_documents.append((url, combined_score))

#     # Sort the documents based on the combined score
#     ranked_documents.sort(key=lambda x: x[1], reverse=True)

#     return ranked_documents


# def thesearch(query):
#     inverted_index_directory = r'E:\salmandsa\invertedindexdirectory'
#     ranked_documents = rank_documents(query, inverted_index_directory)
#     json_file_path = r'E:\salmandsa\url_list.json'

#     with open(json_file_path, 'r') as file:
#         data = json.load(file)

#     url_list = [data[url] for url, _ in ranked_documents]
#     return url_list


# # Example usage:
# query = "your query here"
# result = thesearch(query)
# print(result)
