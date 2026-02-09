import pdfplumber
import re

def read_pdf(path):
    text=""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            t=page.extract_text()
            if t:
                text+=t
    return text

def read_txt(path):
    with open(path) as f:
        return f.read()

def extract_fields(file):

    text = read_pdf(file) if file.endswith(".pdf") else read_txt(file)

    patterns={
        "policy_number":r"Policy Number:\s*(\S+)",
        "policyholder_name":r"Policyholder Name:\s*(.+)",
        "date":r"Date:\s*(\S+)",
        "time":r"Time:\s*(.+)",
        "location":r"Location:\s*(.+)",
        "description":r"Description:\s*(.+)",
        "claim_type":r"Claim Type:\s*(.+)",
        "estimated_damage":r"Estimated Damage:\s*(\d+)"
    }

    data={}
    for k,p in patterns.items():
        m=re.search(p,text,re.I)
        if m:
            val=m.group(1)
            if k=="estimated_damage":
                val=int(val)
            data[k]=val

    return data
