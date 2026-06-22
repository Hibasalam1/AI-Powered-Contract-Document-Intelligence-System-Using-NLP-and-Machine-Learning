from flask import Flask, render_template, request
import os

from models.pdf_reader import extract_text
from models.text_preprocessing import preprocess_text
from models.text_mining import text_mining_analysis
from models.keyword_extractor import extract_keywords
from models.pos_tagger import get_pos_tags
from models.entity_extractor import extract_entities
from models.summarizer import generate_summary
from models.question_answering import answer_question
from models.document_info import extract_document_info
from models.document_classifier import classify_document
from models.risk_detector import detect_risks
from models.clause_extractor import extract_clauses
from models.document_stats import get_document_stats
from models.ml_classifier import classify_document_ml
from models.timeline_extractor import extract_timeline

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

document_text = ""


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    global document_text

    file = request.files["pdf_file"]

    if file.filename == "":
        return "No file selected."

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    text = extract_text(filepath)

    document_text = text

    # NLP Preprocessing
    words = preprocess_text(text)

    # Text Mining
    text_mining = text_mining_analysis(words)

    # Keywords
    keywords = extract_keywords(words)

    # POS Tagging
    pos_tags = get_pos_tags(words)

    # Named Entities
    entities = extract_entities(text)

    # Summary
    summary = generate_summary(text)

    # Document Information
    document_info = extract_document_info(text)

    # Timeline Extraction
    timeline_info = extract_timeline(text)

    # Machine Learning Classification
    ml_document_type, confidence = classify_document_ml(text)

    # Document Classification
    document_type = classify_document(text)

    # Risk Detection
    risk_data = detect_risks(words)

    risks = risk_data["risks"]
    risk_score = risk_data["score"]
    risk_level = risk_data["level"]

    # Clause Extraction
    clauses = extract_clauses(text)

    # Dashboard Statistics
    stats = get_document_stats(
        text,
        entities
    )

    return render_template(
    "result.html",
    text=text,
    summary=summary,
    entities=entities,
    text_mining=text_mining,
    keywords=keywords,
    pos_tags=pos_tags,
    document_info=document_info,
    timeline_info=timeline_info,
    document_type=document_type,
    ml_document_type=ml_document_type,
    confidence=confidence,
    risks=risks,
    risk_score=risk_score,
    risk_level=risk_level,
    clauses=clauses,
    stats=stats
)


@app.route("/ask", methods=["POST"])
def ask():

    global document_text

    question = request.form["question"]

    answer = answer_question(
        question,
        document_text
    )

    return render_template(
        "answer.html",
        question=question,
        answer=answer
    )


if __name__ == "__main__":

    app.run(debug=True)