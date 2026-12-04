# FDA 510(k) predicates and testing standards in Python

Which predicate device did each FDA 510(k) clearance rest on, and which consensus standards was it tested to? openFDA carries the clearance metadata. The answer sits in the 510(k) Summary PDF FDA publishes for each decision.

This repository holds 3,472 rows read from those Summary PDFs (clearances decided January 2, 2025 to October 30, 2026, across 713 product codes) and one Python script that answers the common questions in a single run: the most cited predicates, how often ISO 10993 and IEC 60601 appear, the sterile and non sterile split, and the top product codes. Version 2 is 6.5 times the size of version 1 (529 rows, 2026 only).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24825211.svg)](https://zenodo.org/records/24825211)

## Run it

Python 3.9 or newer, standard library only.

```bash
git clone https://github.com/specstream/fda-510k-predicate-standards-python
cd fda-510k-predicate-standards-python
python analyze.py
```

Output on the shipped file:

```text
3472 clearances, decided 2025-01-02 to 2026-10-30

Predicates
  name at least one predicate                  3382   97.4%
  name two or more                             1393   40.1%

Most cited predicate devices
  K223544  cited by 12 clearances
  K142260  cited by 12 clearances
  K173961  cited by 12 clearances
  K191256  cited by 11 clearances
  K181703  cited by 10 clearances
  K210855  cited by 9 clearances
  K212533  cited by 9 clearances
  K241322  cited by 8 clearances
  K151455  cited by 8 clearances
  K163194  cited by 8 clearances

Standards cited
  ISO 10993 (biocompatibility)                 1587   45.7%
  IEC 60601 (electrical safety and EMC)        1136   32.7%
  IEC 62304 (software life cycle)               646   18.6%
  ISO 14971 (risk management)                   550   15.8%
  IEC 62366 (usability)                         424   12.2%
  IEC 62133 (batteries)                         190    5.5%
  ISO 11135 (ethylene oxide sterilization)      256    7.4%
  ISO 11137 (radiation sterilization)           178    5.1%

ISO 10993 against IEC 60601
  both                                          745   21.5%
  ISO 10993 only                                842   24.3%
  IEC 60601 only                                391   11.3%
  neither                                      1494   43.0%

Sterility as the Summary states it
  not stated                                   2278   65.6%
  sterile                                       735   21.2%
  non sterile                                   459   13.2%

Sterilization methods named
  Ethylene oxide                                419   12.1%
  Steam                                         173    5.0%
  Gamma radiation                               155    4.5%
  Electron beam                                  46    1.3%
  Hydrogen peroxide                               3    0.1%

Top product codes
  QIH                                           162    4.7%
  GEX                                           129    3.7%
  LLZ                                           102    2.9%
  IYN                                            93    2.7%
  GEI                                            91    2.6%
  HRS                                            82    2.4%
  OLO                                            71    2.0%
  OHS                                            64    1.8%
  NHA                                            60    1.7%
  HGX                                            58    1.7%

Review panels
  Radiology                                     681   19.6%
  Orthopedic                                    476   13.7%
  General, Plastic Surgery                      440   12.7%
  Cardiovascular                                433   12.5%
  Dental                                        239    6.9%
  Neurology                                     205    5.9%
  Gastroenterology, Urology                     204    5.9%
  General Hospital                              143    4.1%
```

## What the numbers say

* 3,382 of 3,472 clearances (97.4%) name a predicate, and 1,393 name two or more. Together they name 5,448 distinct predicate devices.
* 2,714 Summaries (78.2%) cite at least one consensus standard, 4 at the median and up to 48.
* ISO 10993 biocompatibility leads with 1,587 clearances (45.7%), ahead of IEC 60601 electrical safety with 1,136 (32.7%); 745 cite both.
* IEC 62304 software life cycle appears in 646 Summaries and ISO 14971 risk management in 550. QIH automated radiological image processing software is the top product code with 162 clearances.
* Dental implants dominate the most cited predicates: Nobel Biocare NobelActive (K142260, 12) and the Straumann BLX line (K173961 with 12, K191256 with 11, K181703 with 10). The Guangdong Newdermo LED light therapy mask (K223544) is cited 12 times by new light based wrinkle devices.
* Most Summaries do not state sterility (2,278). Of the methods named, ethylene oxide leads with 419, then steam with 173 and gamma radiation with 155.

## Data

`data/fda_510k_predicates_standards_2026.csv`, one row per clearance:

K number, Decision date, Applicant, Device, Product code, Device class, Panel, Predicate devices, Reference devices, Standards cited, Standard families, FDA guidance cited, Software documentation, Sterility, Sterilization method, Indications for use (excerpt), Summary pages, Summary PDF, Extracted at.

Every value is read literally from the Summary and left blank where the Summary prints nothing. Each row links its Summary PDF on accessdata.fda.gov. No row carries a contact name, email address or phone number: a script checked every cell before release and found 0 emails and 0 phone numbers.

The data is CC BY 4.0; the code is MIT.

## Live and complete

This file is a snapshot. SpecStream keeps the full record current:

* [FDA 510(k) predicates and standards](https://specstream.ai/data/fda-510k-predicates): the same 3,472 clearances as 71 ready lists by specialty, product code, standard, FDA guidance and year
* [Every FDA device clearance and approval](https://specstream.ai/data/fda-clearances), refreshed daily
* [SpecStream as a Basil Systems alternative](https://specstream.ai/alternatives/basil-systems) for predicate and regulatory intelligence
* [Weekly FDA monitor of 510(k) and PMA clearances and warning letters](https://specstream.ai/fda-monitor)
* [Free 510(k) device lookup by device, applicant, panel and product code](https://specstream.ai/tools/fda-510k-device-lookup)

[SpecStream](https://specstream.ai) is the live web data engine: ask for data in plain words and get structured rows with a source URL for each value, through the workspace, the API or the MCP server. Sign up and the first $2 of credit is on us, no card.

## Same data elsewhere

* Hugging Face: [the dataset with its viewer](https://huggingface.co/datasets/SpecStreamAI/fda-510k-predicates-standards-2026)
* Kaggle: [FDA 510(k) Predicates and Testing Standards 2026](https://www.kaggle.com/datasets/specstream/fda-510k-predicates-standards-2026)
* Zenodo, version 2 DOI 10.5281/zenodo.24825211: [zenodo.org/records/24825211](https://zenodo.org/records/24825211)
* How the extraction works, with the pitfalls: [the write up on Dev.to](https://dev.to/specstream/extracting-predicate-devices-and-iso-10993-iec-60601-testing-standards-from-529-live-2026-fda-13j5)

## Cite

SpecStream SAS (2026). FDA 510(k) Predicate Devices and Testing Standards, 2025 and 2026 (version 2.0.0). Zenodo. DOI 10.5281/zenodo.24825211, https://zenodo.org/records/24825211
