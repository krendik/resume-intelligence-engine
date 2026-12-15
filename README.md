# Résumé Intelligence Engine

[Explore Michael Krenek’s live portfolio](https://michael-krenek.miguelitoroy.chatgpt.site)

How can a recruiter check a candidate’s experience against a job description? This project pairs a browser-based evidence search with a Python tool for checking the text extracted from application documents.

## Try it in two minutes

Open the live portfolio or download the repository and open index.html locally. No API key or server is required.

1. In **Ask about Michael**, ask “What was his role in Air Guardian?” and follow up with “Tell me more.”
2. In **Job fit**, enter one requirement per line. Compare “Automate regulatory reporting with Python” with “PMP certification required.” The first retrieves a project example. The second flags a gap for review.
3. In **Monitoring lab**, inject a synthetic spike. Watch the rolling average cross 5 ppm and recover. Export the last 60 simulated minutes as CSV.

The monitoring lab is a separate example of field data visualization. Its threshold is illustrative and its readings are synthetic.

## Check a résumé locally

Use Python 3.10 or newer. Plain text and DOCX need only the standard library. PDF extraction requires Poppler’s pdftotext on your PATH.

```sh
python intelligence.py sample-resume.txt example.txt
python -m unittest
```

The audit reports extracted character count, a basic extraction warning and shared or missing terms for each line. Replace the sample paths with local files. Keep private documents outside this repository. Check reading order manually, especially for scanned PDFs, headers and tables.

## How the assistant works

- resume.json contains the public professional profile and seven labeled topics.
- build.py trains a multinomial Naive Bayes classifier with Laplace smoothing. Run python build.py after editing the profile or template.html to regenerate index.html.
- The browser ranks topics using unique known query tokens and equal priors. It displays curated answers and handles simple follow-ups using the last topic. Clear conversation resets the local history.
- Job fit uses the same topic classifier. The Python audit uses literal word overlap. Neither method verifies seniority, handles all negations or predicts an employer’s screening decision.

Questions and job descriptions are processed in the browser. The Python audit reads local files without network calls.

## Optional browser tests

With Playwright for Python and Chromium installed, run python smoke.py to check responsive layout, downloads, sample answers and simulated alerts.
