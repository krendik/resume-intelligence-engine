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

## Monitoring and reporting

Open Monitoring lab. Select Mesa, Orchard or River, change the alert level and inject a six-minute spike. Each simulated minute includes TVOC, wind speed and wind direction. The stations are fictional. The Reports tab freezes the last hour and offers CSV, JSON and a printable summary.

Run the batch report with Python 3.10+ using the sample data or a CSV downloaded from Reports.

```sh
python reporting.py sample-monitoring.csv --threshold 5
node test_engine.js
```

Compare with sample-report.json. At 5 ppm the three stations have 4, 6 and 0 elevated windows respectively, forming two separate events overall. The report counts complete five-minute windows at or above the threshold, combines consecutive elevated windows and restarts after a gap. Missing minutes are measured between each station’s first and last observation. The Python report rejects duplicate timestamps and invalid TVOC values. It does not validate wind measurements. These are illustrative calculations, not a compliance determination.

## How the assistant and job comparison work

- engine.js maps curated synonyms to evidence topics. Try “third-party suppliers” for vendor coordination. The comparison flags selected credential and tenure phrases for manual verification. It does not estimate a screening probability.
- app.js retrieves evidence locally and handles simple follow-ups. The fallback classifier uses seven labeled topics from resume.json with Laplace smoothing. If your browser offers the [Prompt API](https://developer.chrome.com/docs/ai/prompt-api), you can enable on-device generation. The browser may first require a model download. Generated summaries can be wrong, so compare with the displayed source passages.
- Questions and role descriptions remain in the page. No API key is required. Avoid putting private application files in the repository.
- Run python build.py after editing template.html, engine.js, app.js or resume.json. The generated index.html includes all application code for offline use.

## Browser tests

With Playwright for Python and Chromium installed, run python smoke.py for responsive layout, downloads, sample answers and simulated alerts.
