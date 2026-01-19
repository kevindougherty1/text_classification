
import tensorflow as tf

def fit_label_encoder(labels):
    encoder = tf.keras.layers.StringLookup( # maps strings to integer IDs
        output_mode='int', # the output is an integer for each label
        num_oov_indices=0 # no 'out of vocab' bucket, assume all labels are known
    )
    encoder.adapt(labels) # layer scans the labels list and builds a vocabulary
    return encoder # returns fitted label encoder