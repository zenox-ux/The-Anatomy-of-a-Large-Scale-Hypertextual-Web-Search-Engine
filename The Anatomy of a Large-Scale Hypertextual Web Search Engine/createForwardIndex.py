#nltk used for tokenization,stemming and frequency distribution 
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist
from nltk.stem import SnowballStemmer
# from nltk.corpus import stopwords

# json module to work with json files
import json 

# os module to work with the file system
import os

# global variables initialized
count = 0 #counts total number of documents processed
batch_count = 0 #counts number of batches 

doc_id=0 # this variable gives doc ids
url_list=[] # stores urls at index corresponding index


# Function to create forward index
# Arguments:
# input_directory - Directory containing newsdata in json files
# output_directory - Directory in which forward index is saved
# output_prefix - foward_index files created with this prefix
# batch_size - maximum number of articles allowed to be saved in a single forward_index json file 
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
def Create_Forward_Index(input_directory,output_directory,output_prefix='forward_index', batch_size=10000):
    global count
    global batch_count
    global doc_id
    # list initialized to hold forward index entries
    forward_index_list = [] 

    #list for storing urls
    global url_list

    # English stemmer initialized
    stemmer = SnowballStemmer("english")  

    # some stop words are added and saved in a set (as they allow faster memberhsip tests) 
    # stop_words = set(stopwords.words('english'))
    additional_stop_words = ['@', '.', ',', '”', '\'', '“', ';', ':', '-', "and"]
    stop_words.update(additional_stop_words)

    # news articles loaded in articles variable
    with open(input_directory, 'r') as inputFile:
        articles = json.load(inputFile)

        # loop to iterate through all articles in the input file
        for article in articles:

            # content and title of each article is tokenized and saved in words list
            words = word_tokenize(article['content'])
            title = word_tokenize(article['title'])
            words.extend(title)
            
            # each word in the words list is reduced to its base form and saved in list 
            stemmed_words = [stemmer.stem(word) for word in words]
            # words converted to lower case and saved if they are not stop words and are alpha numeric
            filtered_stem_words = [word.lower() for word in stemmed_words if word not in stop_words and word.isalnum()]
            #frequency distribution of words created 
            freq_dist = FreqDist(filtered_stem_words)

            # Increase frequency of title words (helps in ranking algorithm later)
            for word in title:
                freq_dist[word.lower()] += 10
            
            # dictioray to store forward index entry of a single article
            # url id saved (serves as doc id as its unique)
            # empty dictionary for word (to store position and frequency)
            url_list.append(article['url'])
            forward_index = {"u": doc_id, "w": {}}
            doc_id+=1

            #loops thtough each word in the filtered stem words
            #if word is not in the dictionary, add its frequency and position
            #if word is already in the dictionary,just append its postion 
            #as a result of this loop, a dictoinary for one article is created
            for position, word in enumerate(filtered_stem_words):
                if word in forward_index["w"]:
                    forward_index["w"][word]["p"].append(position)
                else:
                    forward_index["w"][word] = {"f": freq_dist[word], "p": [position]}

            #append this forward_index dict to fowrard_index list
            forward_index_list.append(forward_index)
            #counts and prints articles process
            count += 1#counts docs
            print(f"\ndocs processed: {count}\n")

            # if 10000 aritcles processed, create a json file using the prfix and batch count
            # dump the list of dictionaries in that file
            if count % batch_size == 0:
                print(f"10k done\n")
                batch_count += 1
                output_file = os.path.join(output_directory, f"{output_prefix}_{batch_count}.json")
                with open(output_file, 'w') as json_file:
                    json.dump(forward_index_list, json_file)
                forward_index_list = [] #list reset for next batch

        # if some newsdata file didnt had 10k articles,
        # dump it's forward index in the same way as above   
        if forward_index_list:
            batch_count += 1
            output_file = os.path.join(output_directory, f"{output_prefix}_{batch_count}.json")
            with open(output_file, 'w') as json_file:
                json.dump(forward_index_list, json_file)
        

    
## main
# path to directory in which forward_index is saved
output_directory=r'E:\salmandsa\forwardindexdirectory'
# output prefix
output_prefix='forward_index_combined'

#path to input directory containing newsdata
input_directory_path = r'C:\Users\Asus\Downloads\dataverse_files\nela-gt-2022.json\nela-gt-2022\newsdata'

#path of file to store url list
url_list_path=r"E:\salmandsa\url_list.json"

# List of all josn files in the input directory
all_files = [os.path.join(input_directory_path, file) for file in os.listdir(input_directory_path) if file.endswith('.json')]


# counts number of files created for forward_index
fcount=0



# loop to create forward index of all files 
for file_path in all_files:
    # Create forward index with batch size 10000 in the specified output directory
    Create_Forward_Index(file_path, output_directory, output_prefix, batch_size=10000)
    
    print(f"\nFILE = {fcount+1} \n")
    fcount+=1
    # loop terminates if 100,000 articles processed
    if count>=100000:
        break


# Write the updated data back to the JSON file

# Check if the url file exists and create if it doesnt
if not os.path.exists(url_list_path):   
    # If it doesn't exist, create an empty file
    open(url_list_path,"w").close()

# Write the urls data back to the JSON file

with open(url_list_path, "w") as json_file_write:
    json.dump(url_list, json_file_write)



    