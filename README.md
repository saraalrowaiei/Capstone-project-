# PhishGuard — Phishing URL Detection

**Data Science Capstone | Sara Alrowaiei | DSB-pt-4**

PhishGuard is a machine learning application that helps users identify potentially suspicious URLs before clicking. The project combines data science and cybersecurity, with Recall as the main evaluation metric to reduce missed phishing URLs.

## Live application

**[Open PhishGuard](https://phishguard-sara.streamlit.app/)**

1. Enter a website URL.
2. Click **Analyze URL**.
3. Review the phishing score, classification and security recommendation.

URLs with a phishing score of 40% or higher are flagged as potentially phishing. Predictions are advisory and do not guarantee website safety.

## Application preview

![PhishGuard application home screen](screenshots/application-preview.webp)

- [Likely legitimate prediction example](screenshots/likely-legitimate.webp)
- [Potential phishing detection example](screenshots/potential-phishing.webp) — uses a documentation-only IP address, not a verified live phishing website.

## Methodology

- Collected URLs from PhishTank, OpenPhish, Tranco and public website sitemaps, including genuine subdomains.
- Extracted URL-based features and grouped data by registered domain to reduce data leakage.
- Compared Logistic Regression, Random Forest and Linear SVM using grouped cross-validation and hyperparameter tuning.

## Final model

Random Forest was selected based on its highest cross-validation Recall.

| Metric | Result |
| --- | ---: |
| Cross-validation Recall | 94.15% |
| Validation Recall (tuned threshold) | 95.22% |
| Test Recall | 84.96% |
| Test Precision | 85.09% |

The 95% Recall target was not achieved on the main test set. Full methodology, model comparisons and error analysis are available in the final notebook and presentation.

## Project files

| File / folder | Description |
| --- | --- |
| [Final notebook](Phishing_URL_Detection_Submission.ipynb) | Data preparation, analysis, model training and evaluation |
| [Presentation/](Presentation/) | [Final presentation deck](Presentation/PhishGuard%20Presentation.pptx) |
| [app.py](app.py) | Streamlit application |
| [features.py](features.py) | URL feature extraction |
| [data/](data/) | Saved dataset snapshots |
| [models/](models/) | Trained submission model |
| [screenshots/](screenshots/) | Application screenshots |
| [requirements.txt](requirements.txt) | Python dependencies |
| [Background image](phishguard_phishing_background.jpg) | Application visual asset |

## Run locally

Use Python 3.13 and run the following commands from the repository folder:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

To reproduce the analysis, open the final notebook in Jupyter and run its cells using the saved dataset snapshots (`collect_new_data = False`).

## Limitations

PhishGuard analyzes URL characteristics rather than website content or reputation. Unfamiliar domains and legitimate subdomains may be misclassified. The application supports, but does not replace, manual security verification.
