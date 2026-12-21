from pypdf import PdfReader


def read_pdf(path):
    reader = PdfReader(path)
    return "\n".join((page.extract_text() or "") for page in reader.pages)


for name in ["invoice_clean_01.pdf", "invoice_messy_01.pdf"]:
    text = read_pdf(f"samples/{name}")
    print("=====", name, "=====")
    print(text)
    print("Characters:", len(text))


try:
    read_pdf("samples/nothing_here.pdf")
except FileNotFoundError:
    print("That PDF does not exist.")
