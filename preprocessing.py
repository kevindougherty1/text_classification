
stopwords = ['a', "the", "and", "is", "to", "in", "of", "for", "on", "with"] # words removed from text

def standardize(sentence):
    sentence = sentence.lower() # converts sentence to lowercase
    words = sentence.split() # splits the sentence on whitespace
    filtered = [w for w in words if w not in stopwords] # loops over every word w in words, keeps only those not in stopwords

    return ' '.join(filtered) # glues the words back into a single string with one space between them

