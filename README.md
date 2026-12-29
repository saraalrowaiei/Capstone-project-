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

## Dataset overview

The dataset was collected from OpenPhish and PhishTank (phishing URLs), Tranco and public website sitemaps (legitimate URLs). Genuine non-www subdomains were included to improve data diversity.

- **Original cleaned dataset:** 83,908 URLs (50.08% legitimate and 49.92% phishing).
- **Final dataset:** 98,671 unique URLs, including the reserved legitimate-subdomain challenge set.

| Dataset split | URLs |
| --- | ---: |
| Training | 76,921 |
| Main test | 16,782 |
| Additional legitimate challenge | 4,968 |
| **Total** | **98,671** |

The training data contained 56.44% legitimate and 43.56% phishing URLs. Saved data snapshots are available in [data/](data/). Treat URLs in the datasets as untrusted; do not open them.

## Project workflow and methodology

1. Collect, clean and normalize URLs, removing duplicates and conflicting labels.
2. Explore the data and extract 18 numerical and binary candidate URL features.
3. Split the data by registered domain to reduce leakage and evaluate unfamiliar domains.
4. Compare Logistic Regression, Random Forest and Linear SVM using five-fold grouped cross-validation and GridSearchCV with Recall as the scoring metric.
5. Select the best model and tune its decision threshold on validation predictions.
6. Evaluate on held-out data, interpret the results using feature importance and SHAP, and deploy the trained model using Streamlit.

## Final model

Random Forest was selected based on its highest cross-validation Recall. The final pipeline uses 14 features selected with SelectKBest (ANOVA F-test) and a tuned decision threshold of 0.40.

| Metric | Result |
| --- | ---: |
| Cross-validation Recall | 94.15% |
| Validation Recall (tuned threshold) | 95.22% |
| Test Recall | 84.96% |
| Test Precision | 85.09% |

The 95% Recall target was not achieved on the main test set. Full methodology, model comparisons and error analysis are available in the final notebook and presentation.

## Technologies used

- **Python and Jupyter Notebook:** development and analysis.
- **Pandas and NumPy:** data processing.
- **Scikit-learn and Joblib:** model training, evaluation and serialization.
- **Matplotlib, Seaborn and SHAP:** visualization and explainability.
- **Streamlit:** public application deployment.

## Repository structure

```text
Capstone-project-/
├── Presentation/
│   └── PhishGuard Presentation.pptx
├── data/
│   ├── README.md
│   ├── final_balanced_urls.csv
│   └── legitimate_subdomain_candidates.csv
├── models/
│   ├── README.md
│   └── phishing_model_submission.pkl
├── screenshots/
│   ├── application-preview.webp
│   ├── likely-legitimate.webp
│   └── potential-phishing.webp
├── Phishing_URL_Detection_Submission.ipynb
├── app.py
├── features.py
├── phishguard_phishing_background.jpg
├── requirements.txt
├── .gitignore
└── README.md
```

| Deliverable | Description |
| --- | --- |
| [Final Jupyter notebook](Phishing_URL_Detection_Submission.ipynb) | Complete data analysis, model development and evaluation |
| [Final presentation](Presentation/PhishGuard%20Presentation.pptx) | Project overview, methodology, findings and demonstration |
| [PhishGuard application](https://phishguard-sara.streamlit.app/) | Interactive phishing URL detection tool |

## Run locally

Use Python 3.13 and run the following commands from the repository folder:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

To reproduce the analysis, open the final notebook in Jupyter and run its cells using the saved dataset snapshots (`collect_new_data = False`).

## Limitations

PhishGuard analyzes URL characteristics rather than website content or reputation. Unfamiliar domains and legitimate subdomains may be misclassified. The additional legitimate-subdomain challenge produced a 45.21% false-positive rate, highlighting an opportunity to improve generalization. The application supports, but does not replace, manual security verification.
