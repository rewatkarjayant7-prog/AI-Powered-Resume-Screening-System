import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load Spacy English model once
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading language model for the spacy POS tagger")
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def preprocess_text(text: str) -> str:
    """
    Cleans and tokenizes text. Returns a lowercase, 
    lemmatized string without stopwords and punctuation.
    """
    if not text:
        return ""
    
    doc = nlp(text.lower())
    tokens = [
        token.lemma_ for token in doc 
        if not token.is_stop and not token.is_punct and not token.is_space
    ]
    return " ".join(tokens)

def calculate_similarity(resume_text: str, jd_text: str) -> float:
    """
    Calculates the Cosine Similarity between the preprocessed
    resume text and job description text using TF-IDF.
    """
    # Preprocess
    clean_resume = preprocess_text(resume_text)
    clean_jd = preprocess_text(jd_text)

    if not clean_resume or not clean_jd:
        return 0.0

    # Vectorize
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([clean_jd, clean_resume])
    
    # Cosine Similarity between JD (index 0) and Resume (index 1)
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    score = float(similarity[0][0])
    
    return round(score * 100, 2) # Return percentage (0 to 100)

def extract_missing_skills(resume_text: str, jd_text: str) -> list[str]:
    """
    Extracts key noun chunks (skills/requirements) from the job description
    and checks if they are missing in the resume text.
    """
    if not resume_text or not jd_text:
        return []

    # Process texts
    resume_doc = nlp(resume_text.lower())
    jd_doc = nlp(jd_text.lower())

    # Get lemmatized tokens from the resume to check against
    resume_lemmas = {token.lemma_ for token in resume_doc if not token.is_punct and not token.is_space}

    missing_skills = []
    
    # Simple extraction using noun chunks from JD
    for chunk in jd_doc.noun_chunks:
        # Ignore pronouns and very short words
        if chunk.root.pos_ == "PRON" or len(chunk.text) <= 2:
            continue
            
        # Check if the main head of the chunk (lemma) is in the resume
        if chunk.root.lemma_ not in resume_lemmas:
            # Add the clean text of the chunk (excluding determiners like "the", "a")
            clean_chunk = " ".join([token.text for token in chunk if token.pos_ != "DET"])
            if clean_chunk and clean_chunk not in missing_skills:
                missing_skills.append(clean_chunk)
                
    # Deduplicate and return top 10 to avoid overwhelming the user
    unique_missing = list(dict.fromkeys(missing_skills))
    return unique_missing[:10]
