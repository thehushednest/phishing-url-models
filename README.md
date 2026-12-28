# Phishing link detection: four simple models (2021)

Decides whether a link looks like phishing, using simple features such as its length, its age and whether it has a certificate.

This is work from 2021, shared as it was: a snapshot, not state of the art. The code was tidied up in 2026 so it runs on its own.

| Folder | Model | Test accuracy in 2021 |
|---|---|---|
| `decision_tree/` | Decision tree | about 93% |
| `random_forest/` | Random forest | about 94% |
| `svm/` | Linear SVM | about 89% |
| `combined/` | Majority vote of the three | about 94% |

These come from one split of 1,677 links (80% training, 20% test), so small differences between models don't mean much.

## Run it

```sh
pip install -r requirements.txt
python random_forest/train.py data.csv
```

## Data

The 2021 data is not included. Your CSV needs one row per link, numeric feature columns, and a `Label` column: 1 for phishing, 0 for safe. The features used in 2021:

`Have_IP, Have_At, URL_Length, URL_Depth, Redirection, https_Domain, Shortened, Prefix/Suffix, Sub-domain, DNS_Record, Number_of_Param, Number_of_Period, Web_Traffic, StatusBar_Costumized, Forward, SSL, Iframe_Redirect, Domain_Age`

The links came from PhishTank and the University of New Brunswick URL dataset (2016).
