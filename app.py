
from flask import Flask, render_template, request
from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from semantic_matcher import calculate_semantic_match
from job_recommender import recommend_jobs
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
import os
import uuid

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {"pdf"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/", methods=["GET", "POST"])
def home():

    skills = []
    match_score = None
    recommendations = []
    error_message = None

    if request.method == "POST":

        resume = request.files.get("resume")
        job_description = request.form.get(
            "job_description", ""
        ).strip()

        if not resume or resume.filename == "":
            error_message = "Please upload your resume."

        elif not allowed_file(resume.filename):
            error_message = "Only PDF files are allowed."

        elif not job_description:
            error_message = "Please enter a job description."

        else:

            filename = secure_filename(resume.filename)

            unique_filename = (
                uuid.uuid4().hex + "_" + filename
            )

            file_path = os.path.join(
                app.config["UPLOAD_FOLDER"],
                unique_filename
            )

            try:

                resume.save(file_path)

                if os.path.getsize(file_path) == 0:
                    error_message = "The uploaded PDF is empty."

                else:

                    resume_text = extract_resume_text(file_path)

                    if not resume_text.strip():
                        error_message = (
                            "Unable to extract text from this PDF. "
                            "Please upload a text-based PDF."
                        )

                    else:

                        skills = extract_skills(resume_text)

                        match_score = calculate_semantic_match(
                            resume_text,
                            job_description
                        )

                        recommendations = recommend_jobs(skills)

                        if not skills:
                            error_message = (
                                "No recognized skills were found "
                                "in your resume."
                            )

            except Exception as error:

                print("Error:", error)

                error_message = (
                    "Something went wrong while processing "
                    "your resume. Please try another PDF."
                )

            finally:

                if os.path.exists(file_path):
                    os.remove(file_path)

    return render_template(
        "index.html",
        skills=skills,
        match_score=match_score,
        recommendations=recommendations,
        error_message=error_message
    )


@app.errorhandler(RequestEntityTooLarge)
def handle_large_file(error):

    return render_template(
        "index.html",
        skills=[],
        match_score=None,
        recommendations=[],
        error_message="File size must be less than 5 MB."
    ), 413


if __name__ == "__main__":
    app.run(debug=True)
