# PhishGuard — Phishing URL Detection

**Data Science Capstone | Sara Alrowaiei | DSB-pt-4**

PhishGuard is a machine learning project that identifies potentially suspicious URLs using their textual characteristics. As a Computer Science with Cybersecurity student, I chose this project to combine data science with a real cybersecurity problem: helping users recognize suspicious links before clicking.

## Project aim

Detect phishing URLs while minimizing false negatives. Recall is the main evaluation metric because missing a phishing URL can expose users to security risks. The project aimed for at least 95% phishing Recall.

## Live application

**Public website:** deployment pending. The verified website link will be added here once PhishGuard is live.

- [Final presentation (PowerPoint)](Presentation/PhishGuard%20Presentation.pptx)
- [Final notebook](Phishing_URL_Detection_Submission.ipynb)

## How to use PhishGuard

1. Open the Streamlit application.
2. Enter a URL in the scanner and select **Analyze URL**.
3. Review the phishing score and recommendation. Scores of 40% or higher are flagged as potentially phishing.

The prediction is advisory and does not guarantee that a website is safe.

## Application screenshots

**Example 1 — Likely legitimate (3.94% phishing score)**

![PhishGuard scanner showing a likely legitimate prediction](screenshots/likely-legitimate.webp)

**Example 2 — Potential phishing detected (91.50% phishing score)**

![PhishGuard scanner showing a potential phishing warning](screenshots/potential-phishing.webp)

The second URL uses a documentation-only IP address as an illustrative test case; it is not a verified live phishing website. Both examples show model predictions, not guarantees of website safety.

## Project data and methodology

- Data sources: PhishTank, OpenPhish, Tranco and public website sitemaps.
- Original cleaned dataset: 83,908 URLs; 50.08% legitimate and 49.92% phishing.
- Additional genuine non-www subdomain examples were collected to improve training diversity.
- Final modeling dataset: 98,671 unique URLs, including 76,921 training URLs, 16,782 main-test URLs and 4,968 additional legitimate challenge URLs.
- Registered-domain grouping reduces train/test leakage. The notebook checks that training and main-test domains do not overlap.
- Extracted and engineered 18 numerical/binary URL features. SelectKBest with ANOVA F-test selected 14 features for Random Forest.
- Compared Logistic Regression, Random Forest and Linear SVM using GridSearchCV (24 configurations per model, five grouped folds, Recall scoring).

## Model results

| Model | Baseline CV Recall | Tuned CV Recall | Main-test Recall |
| --- | ---: | ---: | ---: |
| Logistic Regression | 91.10% | 92.98% | 55.37% |
| Random Forest | 94.14% | 94.15% | 84.96% |
| Linear SVM | 90.45% | 92.13% | 51.95% |

Random Forest was selected based on the highest grouped CV Recall. Lowering its decision threshold to 0.40 achieved 95.22% validation Recall. On the main test, Recall was 84.96% and Precision was 85.09%; the 95% main-test Recall target was not achieved. The other two models used their default decision rules.

The notebook includes confusion-matrix evaluation, feature importance, SHAP and error analysis. Further work includes collecting more representative URLs and testing on new, independent domains.

## Repository structure

```text
Capstone-project-/
├── README.md
├── Phishing_URL_Detection_Submission.ipynb
├── Presentation/
│   └── PhishGuard Presentation.pptx
├── requirements.txt
├── app.py
├── features.py
├── phishguard_phishing_background.jpg
├── screenshots/
│   ├── likely-legitimate.webp
│   └── potential-phishing.webp
├── data/
│   ├── README.md
│   ├── final_balanced_urls.csv
│   └── legitimate_subdomain_candidates.csv
└── models/
    ├── README.md
    └── phishing_model_submission.pkl
```

The notebook, presentation, application source code, background image, data snapshots and compressed trained submission model are included. `app.py` loads `models/phishing_model_submission.pkl` directly.

## Run locally

Create a Python environment and install dependencies:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Launch the notebook with Jupyter and run the cells from top to bottom using the saved CSV snapshots (`collect_new_data = False`). The notebook saves a separate submission model and verifies its predictions.

## Limitations

The model analyzes URL text, not website content or reputation. Source bias and changing phishing patterns affect performance on unfamiliar URLs. The additional legitimate-subdomain challenge had a 45.21% false-positive rate. PhishGuard should support, not replace, manual verification.
