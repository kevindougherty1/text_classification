

from data_loader import load_reviews
from preprocessing import standardize
from vectorizer import fit_vectorizer
from label_encoder import fit_label_encoder
from model import build_model

texts, labels = load_reviews('food_review_data.csv') # load the data

texts = [standardize(t) for t in texts] # preprocess the texts

vectorizer = fit_vectorizer(texts) # vectorize the data
X = vectorizer(texts)

label_encoder = fit_label_encoder(labels) # encode the labels
y = label_encoder(labels)

model = build_model(
    vocab_size=len(vectorizer.get_vocabulary()),
    num_labels=len(label_encoder.get_vocabulary())
)

model.fit(X, y, epochs=5, batch_size=32, validation_split=0.2)

test_review = "This product was amazing, I loved it!"
clean = standardize(test_review)
vec = vectorizer([clean])
pred = model.predict(vec)

label = label_encoder.get_vocabulary()[pred.argmax()]
print("Prediction:", label)



