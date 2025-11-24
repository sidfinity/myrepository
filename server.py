from flask import Flask, redirect
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

MINT_URL = "https://epaperwave.com/download-the-mint-epaper-pdf-for-free-today/"
BS_URL = "https://epaperwave.com/business-standard-epaper-pdf-free-download/"

def extract_drive_link(url):
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(response.text, "html.parser")
    
    all_links = [a["href"] for a in soup.find_all("a", href=True)]
    
    for link in all_links:
        if "drive.google.com" in link and ("view" in link or "file" in link):
            if "view" in link:
                file_id = link.split("/d/")[1].split("/")[0]
                return f"https://drive.google.com/uc?export=download&id={file_id}"
            return link
    return None

@app.route("/")
def home():
    return open("index.html").read()

# Mint route — now automatically redirects to download link
@app.route("/mint")
def mint():
    link = extract_drive_link(MINT_URL)
    if not link:
        return "Mint PDF link not found"
    return redirect(link)  # <-- automatically goes to the PDF download

# BS route — automatically redirects to download link
@app.route("/bs")
def bs():
    link = extract_drive_link(BS_URL)
    if not link:
        return "Business Standard PDF link not found"
    return redirect(link)  # <-- automatically goes to the PDF download

if __name__ == "__main__":
    app.run(debug=True)
