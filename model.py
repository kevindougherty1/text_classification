
import tensorflow as tf

def build_model(vocab_size, num_labels):
    model = tf.keras.Sequential([
        tf.keras.layers.Embedding(vocab_size, 32), # how many distinct word IDs there are
        tf.keras.layers.GlobalAveragePooling1D(), # how many distinct labels
        tf.keras.layers.Dense(32, activation='relu'),
        tf.keras.layers.Dense(num_labels, activation='softmax')
    ])

    model.compile(
        loss='sparse_categorical_crossentropy',
        optimizer='adam',
        metrics=['accuracy']
    )

    return model