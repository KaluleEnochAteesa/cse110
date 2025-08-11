import tkinter as tk
from tkinter import messagebox
import urllib.parse
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import whois
import warnings
import threading

# Suppress warnings
warnings.filterwarnings("ignore")

# Download required NLTK data
nltk.download('stopwords')
nltk.download('punkt')

# Define a function to extract features from URLs
def extract_features(url):
    # Parse the URL
    parsed_url = urllib.parse.urlparse(url)
    
    # Extract the domain
    domain = parsed_url.netloc
    
    # Get the WHOIS information for the domain
    whois_info = whois.whois(domain)
    
    # Extract the creation date and expiration date
    creation_date = whois_info.creation_date
    expiration_date = whois_info.expiration_date
    
    # Tokenize the URL
    tokens = nltk.word_tokenize(url)
    
    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [token for token in tokens if token not in stop_words]
    
    # Join the filtered tokens back into a string
    filtered_url = ' '.join(filtered_tokens)
    
    # Return the extracted features
    return {
        'domain': domain,
        'creation_date': creation_date,
        'expiration_date': expiration_date,
        'filtered_url': filtered_url
    }

# Define a function to classify URLs as malicious or benign
def classify_url(url, model):
    # Extract features from the URL
    features = extract_features(url)
    
    # Convert the features into a vector
    vectorizer = TfidfVectorizer()
    vector = vectorizer.fit_transform([features['filtered_url']])
    
    # Use the model to classify the URL
    prediction = model.predict(vector)
    
    # Return the classification result
    return prediction[0]

# Define a function to train the model
def train_model():
    # Load the dataset of labeled URLs (malicious or benign)
    dataset = pd.read_csv('url_dataset.csv')
    
    # Split the dataset into training and testing sets
    train_urls, test_urls, train_labels, test_labels = train_test_split(dataset['url'], dataset['label'], test_size=0.2, random_state=42)
    
    # Create a TF-IDF vectorizer to convert URLs into vectors
    vectorizer = TfidfVectorizer()
    
    # Fit the vectorizer to the training URLs and transform both the training and testing URLs
    train_vectors = vectorizer.fit_transform(train_urls)
    test_vectors = vectorizer.transform(test_urls)
    
    # Train a random forest classifier on the training data
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(train_vectors, train_labels)
    
    # Return the trained model
    return model

# Create the main window
root = (link unavailable)()
root.title("Link Scanner")

# Create a label and entry for the URL
url_label = tk.Label(root, text="Enter URL:")
url_label.pack()
url_entry = tk.Entry(root, width=50)
url_entry.pack()

# Create a button to scan the URL
def scan_url():
    # Get the URL from the entry
    url = url_entry.get()
    
    # Train the model if it hasn't been trained yet
    if not hasattr(scan_url, 'model'):
        scan_url.model = train_model()
    
    # Classify the URL
    classification_result = classify_url(url, scan_url.model)
    
    # Display the result
    if classification_result == 1:
        messagebox.showwarning("Malicious URL", f"The URL {url} is likely malicious.")
    else:
        messagebox.showinfo("Benign URL", f"The URL {url} is likely benign.")

scan_button = tk.Button(root, text="Scan URL", command=scan_url)
scan_button.pack()

# Create a button to exit the application
def exit_application():
    root.destroy()

exit_button = tk.Button(root, text="Exit", command=exit_application)
exit_button.pack()

# Start the main loop
root.mainloop()


#This code 
#creates a simple GUI with an entry field for the URL, a button to 
# scan the U