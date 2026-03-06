import nltk
import re 
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


#nltk.download('stopwords')
#nltk.download('punkt')
#nltk.download('wordnet')



def clean_text(txt):
    txt = txt.lower()
    txt = re.sub(r'[^a-z0-9\s]','',txt)
    tokens = word_tokenize(txt)
    stop_list = stopwords.words('english')
    tokens = [ w for w in tokens if w not in stop_list ]
    wnl = WordNetLemmatizer()
    tokens = [ wnl.lemmatize(w) for w in tokens ]
    return " ".join(tokens)


text = ["Hi! my name is Adithya Damodara!",
        "Cats are orange & dogs are White??",
        "MY DOG ATE MY HOMEWORK!!",
        "The sun rises in the East and sets in the West."]


cleaned_text = [ clean_text(t) for t in text]

print(cleaned_text)