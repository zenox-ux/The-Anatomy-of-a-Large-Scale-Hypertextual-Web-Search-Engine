import json
import datetime
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.probability import FreqDist
from nltk.stem import SnowballStemmer
from nltk.corpus import stopwords

MIN_WORD_SIZE = 1

def get_breaked_word(word, break_size):
    word_length = len(word)
    breaked_words = []
    i = 0
    while i < word_length and (i + break_size) <= word_length:
        breaked_words.append(word[i: break_size])
        i += 1
    return breaked_words

def get_all_posible_search_indexes_for_word(word):
    word_length = len(word)
    word_break_size = MIN_WORD_SIZE
    all_indexs_for_word = []
    while word_break_size <= word_length:
        all_indexs_for_word += get_breaked_word(word, word_break_size)
        word_break_size += 1
    if word_break_size > word_length:
        all_indexs_for_word += word
    return all_indexs_for_word


def add_forward_index_for_word(actual_word, stemmed_word, all_data, position, doc):
    indexes = get_all_posible_search_indexes_for_word(actual_word)
    indexes += get_all_posible_search_indexes_for_word(stemmed_word)
    indexes = list(set(indexes))
    for index in indexes:
        if not all_data.get(index):
            all_data[index] = dict(
                documents=dict()
            )
        if not all_data[index]['documents'].get(doc['doc_id']):
            all_data[index]['documents'][doc['doc_id']] = dict(
                doc_url=doc['url'],
                positions=[],
                frequency=0
            )
        all_data[index]['documents'][doc['doc_id']]['positions'].append(position)
        all_data[index]['documents'][doc['doc_id']]['frequency'] += 1
    
    return all_data


def create_forward_indexes(path):
    #local is a list of python dictionaries(articles loaded form file)
    with open(path,'r') as airwars:
        articles=json.load(airwars) 
    count=0
    # Initialize a list to store documents
    forward_indexed_data = dict()
    for article in articles:
        #content of first article tokenized
        words = word_tokenize(article['content'])
        #object of PorterStemmer created
        stemmer = SnowballStemmer("english")  

        #only stemming words which are not stop words
        stop_words = set(stopwords.words('english'))
        #adding additional stop words to the set
        additional_stop_words=['@','.',',','”','\'','“',';',':','-']
        stop_words.update(additional_stop_words)
        #stem function called on the list of tokenized words
        stemmed_words=[stemmer.stem(word) for word in words]

        word_position = 0
        for word, stem_word in zip(words, stemmed_words):
            word_position += 1
            if stem_word in stop_words:
                continue
            
            document = {
                "doc_id": article['id'],
                "url": article['url'],
            }

            forward_indexed_data = add_forward_index_for_word(word, stem_word, forward_indexed_data, word_position, document)

    return forward_indexed_data
   
path=r'airwars.json'
print(datetime.datetime.now().isoformat())
forward_indexed_data = create_forward_indexes(path)
with open('new_data.json','w') as f:
    json.dump(forward_indexed_data, f)
print(f"Done")
print(datetime.datetime.now().isoformat())
if forward_indexed_data:
    print(forward_indexed_data.get('air'))
print(datetime.datetime.now().isoformat())
