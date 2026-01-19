
import tensorflow as tf

def fit_vectorizer(sentences):
    vectorizer = tf.keras.layers.TextVectorization(
        standardize=None, # we already lowercased and cleaned the text ourselves
        split='whitespace', # splits the text on space
        output_mode='int', # each word becomes an integer token id
        output_sequence_length=200 # each sentence will have a length of 200 with shorter padded and longer truncated
    )
    vectorizer.adapt(sentences) # layer learns the vocabulary from the data - assigns IDs based on freq and presence
    return vectorizer # returns the fitted layer so we can reuse it