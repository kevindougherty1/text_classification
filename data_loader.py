import csv

def load_reviews(filename):
    texts = [] # stores review texts
    labels = [] # stores corresponding sentiment labeled as either 'positive' or 'negative'

    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f) # reads each row as a dictionary

        for row in reader:
            score = int(row['Score'])
            text = row['Text']

            if score in [1, 2]:
                labels.append("negative")
                texts.append(text)
            elif score in [4, 5]:
                labels.append('positive')
                texts.append(text)

    return texts, labels