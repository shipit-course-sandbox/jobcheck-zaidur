# The data

`jobs_sample.csv` holds 4,000 job listings from the public EMSCAD dataset ("Real or Fake Job Posting Prediction"),
about 5% of them fraudulent. One row per listing:

| Column | Meaning |
|---|---|
| `title` | the job title |
| `company_profile` | what the company says about itself |
| `description` | the job description |
| `requirements` | what the job asks for |
| `benefits` | what the job offers |
| `fraudulent` | `1` = a scam, `0` = a real listing (the label the model learns) |

The text fields are shortened to keep the file small. Personal details in the original (links, emails, phone numbers)
are already replaced by placeholders such as `#URL_…#`.

Source: the public EMSCAD dataset, published by the University of the Aegean.

Questions about the data? Ask Alex in the issues tab.
