# Personal Security Checkup

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25568433.svg)](https://doi.org/10.5281/zenodo.25568433)
[![Live app](https://img.shields.io/badge/Live%20app-Streamlit-E4572E)](https://personal-security-checkup.streamlit.app)
[![License: MIT](https://img.shields.io/badge/License-MIT-1F2A44.svg)](LICENSE)

A free, private self-assessment that helps anyone, anywhere, see how well they protect their own accounts, devices and personal data, and get a ranked action plan to fix the gaps.

**Live app:** https://personal-security-checkup.streamlit.app

**DOI (all versions):** [10.5281/zenodo.25568433](https://doi.org/10.5281/zenodo.25568433)

## What it does

1. **22 quick questions across 7 areas of everyday security:** passwords, sign-in protection (2-step verification), devices, scams and phishing, privacy, Wi-Fi and backups, and exposure awareness.
2. **A security score** from 0 to 100, a rating (Strong, Good, Fair or At risk) and a score for each area.
3. **A personal action plan**, ranked so the changes that protect you most come first, which you can download as a PDF report.
4. **Optional breach checks:**
   - **Password check** that runs in your own browser using the free [Pwned Passwords](https://haveibeenpwned.com/Passwords) k-anonymity service. The password is hashed (SHA-1) on your device and only the first 5 characters of the hash are sent, with response padding turned on. The password never reaches this app's server.
   - **Email check** links to [Have I Been Pwned](https://haveibeenpwned.com/) and [Mozilla Monitor](https://monitor.mozilla.org/). This app never asks for your email address.

## Privacy by design

- No sign-up, no database, no analytics.
- Answers live only in the current browser session and disappear when the page is closed.
- Streamlit usage statistics are switched off in `.streamlit/config.toml`.

## Guidance it is based on

- CISA, *Secure Our World*: use strong passwords and a password manager, turn on multifactor authentication, recognize and report phishing, update software. https://www.cisa.gov/secure-our-world
- UK NCSC, *Cyber Aware*. https://www.ncsc.gov.uk/cyberaware
- Get Cyber Safe (Canada): https://www.getcybersafe.gc.ca/ and the Australian Cyber Security Centre: https://www.cyber.gov.au/

## Scoring

Each answer earns 0 to 3 points. Area scores are the percentage of points earned. The overall score is a weighted average: passwords 20%, sign-in protection 20%, scams and phishing 20%, devices 15%, privacy 10%, Wi-Fi and backups 10%, exposure awareness 5%. Each question has an impact level (1 to 3), and the action plan ranks gaps by impact multiplied by how far the answer is from best practice.

## How to cite

Owusu, E. (2026). *Personal Security Checkup: a private self-assessment of everyday cybersecurity habits* (Version 0.2.1) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25568433

## Run it yourself

```bash
pip install -r requirements.txt
streamlit run app.py
python tests/test_app.py   # scoring and navigation tests
```

## Limitations

This is an educational self-assessment, not a professional security audit. A good score does not guarantee you are safe, and the breach checks only cover breaches known to Have I Been Pwned.

## Author

Edward Owusu, CISA · GRC Analyst and IT Auditor · [ORCID 0009-0002-8422-912X](https://orcid.org/0009-0002-8422-912X) · [edward-owusu.github.io](https://edward-owusu.github.io)

## License

MIT. See [LICENSE](LICENSE).
