
import PyPDF2

def extract_resume_text(pdf_path):
    text = ""

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


if __name__ == "__main__":
    resume_path = input("Enter PDF resume path: ")

    extracted_text = extract_resume_text(resume_path)

    print("\n========== RESUME TEXT ==========\n")
    print(extracted_text)
