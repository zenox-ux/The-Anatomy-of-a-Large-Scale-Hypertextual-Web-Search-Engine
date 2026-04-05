
import json
import os
from collections import defaultdict
import timeit
import hashlib

# function that returns barrel using hashing
# 4000 barrels created
def hash_to_barrel(word):
    hash_object = hashlib.sha256(word.encode())
    hash_value = int(hash_object.hexdigest(), 16)
    return f'barrel_{hash_value % 4000}'
    

# This is the main function. It loads the forward index files, 
# processes each word in each article, assigns them to their respective barrels, 
# and then saves the information in inverted index files. 
def update_inverted_indices(forward_index_directory, inverted_index_directory):

    # Initialize inverted indices for each barrel

    # 4000 default dictionaries created 
    # Each defaultdict will store information related to words with that hash value.
    inverted_indices = {f'barrel_{i}': defaultdict(list) for i in range(4000)}
    

    # List of all forward index files in the forward_index directory
    forward_index_files = [f for f in os.listdir(forward_index_directory) if f.endswith('.json')]

    # Iterating through each forward index file
    for forward_index_file in forward_index_files:
        forward_index_file_path = os.path.join(forward_index_directory, forward_index_file)

        # opening the forward index file
        with open(forward_index_file_path, 'r') as json_file:
            forward_index_data = json.load(json_file)

        # Iterating through each article in the forward index
        for article in forward_index_data:

            # url and word information extracted from current article
            url = article['u']
            words_info = article['w']

            # Go through each word in the article
            for word, info in words_info.items():

                # Find the barrel of current word by its first charactere
                barrel =hash_to_barrel(word)
                try:
                    # Append information to the respective inverted index barrel
                    inverted_indices[barrel][word].append({
                        'u': url,
                        'f': info['f'],
                        'p': info['p']
                    })
                except KeyError:
                    print(f"KeyError: {barrel}")


    # Save the updated inverted indices
    for barrel, inverted_index in inverted_indices.items():
        # find out the path of the barrel(file) in which current inverted_index is to be saved 
        inverted_index_path = os.path.join(inverted_index_directory, f'inverted_index_{barrel}.json')
        # Measure the time it takes to dump the JSON data
        start_time = timeit.default_timer()
        # open that barrel and append the inverted index entry
        with open(inverted_index_path, 'a') as json_file:
            json.dump(inverted_index, json_file)#, indent=2)
            #json_file.write('\n')  # Add newline for each new entry
        elapsed_time = timeit.default_timer() - start_time
        print(f"Dumping took approximately {elapsed_time} seconds.\n")


# input and output paths specified 
forward_index_directory = r'E:\salmandsa\forwardindexdirectory'
inverted_index_directory = r'E:\salmandsa\invertedindexdirectory'

# function to create/update inverted index called
update_inverted_indices(forward_index_directory, inverted_index_directory)