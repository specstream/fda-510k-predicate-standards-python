# FDA 510(k) predicates and testing standards in Python

Which predicate device did each 2026 FDA 510(k) clearance rest on, and which consensus standards was it tested to? openFDA carries the clearance metadata. The answer sits in the 510(k) Summary PDF FDA publishes for each decision.

This repository holds 529 rows read from those Summary PDFs (clearances decided January 5 to October 30, 2026) and one Python script that answers the common questions in a single run: the most cited predicates, how often ISO 10993 and IEC 60601 appear, the sterile and non sterile split, and the top product codes.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24816789.svg)](https://zenodo.org/records/24816789)

## Run it

Python 3.9 or newer, standard library only.

```bash
git clone https://github.com/specstream/fda-510k-predicate-standards-python
cd fda-510k-predicate-standards-python
python analyze.py
```

Output on the shipped file:

```text
529 clearances, decided 2026-01-05 to 2026-10-30

Predicates
  name at least one predicate                   516   97.5%
  name two or more                              184   34.8%

Most cited predicate devices
  K241322  cited by 6 clearances
  K242850  cited by 4 clearances
  K230566  cited by 4 clearances
  K252302  cited by 3 clearances
  K232202  cited by 3 clearances
  K213883  cited by 3 clearances
  K242130  cited by 3 clearances
  K243794  cited by 3 clearances
  K213715  cited by 3 clearances
  K161210  cited by 3 clearances

Standards cited
  ISO 10993 (biocompatibility)                  205   38.8%
  IEC 60601 (electrical safety and EMC)         202   38.2%
  IEC 62304 (software life cycle)               147   27.8%
  ISO 14971 (risk management)                   134   25.3%
  IEC 62366 (usability)                          85   16.1%
  IEC 62133 (batteries)                          60   11.3%
  ISO 11135 (ethylene oxide sterilization)       17    3.2%
  ISO 11137 (radiation sterilization)            11    2.1%

ISO 10993 against IEC 60601
  both                                          145   27.4%
  ISO 10993 only                                 60   11.3%
  IEC 60601 only                                 57   10.8%
  neither                                       267   50.5%

Sterility as the Summary states it
  not stated                                    405   76.6%
  non sterile                                    68   12.9%
  sterile                                        56   10.6%

Sterilization methods named
  Ethylene oxide                                 26    4.9%
  Steam                                           9    1.7%
  Gamma radiation                                 5    0.9%
  Electron beam                                   4    0.8%

Top product codes
  QIH                                            69   13.0%
  LLZ                                            44    8.3%
  IYN                                            42    7.9%
  OLO                                            36    6.8%
  HGX                                            34    6.4%
  DXN                                            24    4.5%
  DQK                                            24    4.5%
  OHS                                            24    4.5%
  JAK                                            21    4.0%
  QAS                                            11    2.1%

Review panels
  Radiology                                     227   42.9%
  Cardiovascular                                 78   14.7%
  Neurology                                      52    9.8%
  General, Plastic Surgery                       41    7.8%
  Obstetrics/Gynecology                          37    7.0%
  Orthopedic                                     20    3.8%
  Gastroenterology, Urology                      13    2.5%
  Dental                                         10    1.9%
```

## What the numbers say

* 516 of 529 clearances (97.5%) name a predicate, and 184 name two or more.
* ISO 10993 biocompatibility (205) and IEC 60601 electrical safety (202) are cited almost equally; 145 clearances cite both.
* IEC 62304 software life cycle appears in 147 Summaries, close to ISO 14971 risk management (134), because software leads this year's mix: QIH automated radiological image processing software is the top product code with 69 clearances.
* Most Summaries do not state sterility at all (405). Of those that name a method, ethylene oxide leads with 26, then steam with 9.
* The most cited predicate is K241322, a Joytech electric breast pump, which 6 new powered breast pumps (product code HGX) rely on.

## Data

`data/fda_510k_predicates_standards_2026.csv`, one row per clearance:

K number, Decision date, Applicant, Device, Product code, Device class, Panel, Predicate devices, Reference devices, Standards cited, Standard families, FDA guidance cited, Software documentation, Sterility, Sterilization method, Indications for use (excerpt), Summary pages, Summary PDF, Extracted at.

Every value is read literally from the Summary and left blank where the Summary prints nothing. Each row links its Summary PDF on accessdata.fda.gov. No row carries a contact name, email address or phone number.

The data is CC BY 4.0; the code is MIT.

## Same data elsewhere

* How the extraction works, with the pitfalls: [the write up on Dev.to](https://dev.to/specstream/extracting-predicate-devices-and-iso-10993-iec-60601-testing-standards-from-529-live-2026-fda-13j5)
* Zenodo, permanent DOI 10.5281/zenodo.24816789: [zenodo.org/records/24816789](https://zenodo.org/records/24816789)
* Kaggle: [FDA 510(k) Predicates and Testing Standards 2026](https://www.kaggle.com/datasets/specstream/fda-510k-predicates-standards-2026)

## Live and complete

This file is a snapshot. SpecStream keeps the full FDA device record current:

* [Every FDA device clearance and approval](https://specstream.ai/data/fda-clearances)
* [Weekly FDA monitor of 510(k) and PMA clearances and warning letters](https://specstream.ai/fda-monitor)
* [Free 510(k) device lookup by device, applicant, panel and product code](https://specstream.ai/tools/fda-510k-device-lookup)

[SpecStream](https://specstream.ai) is the live web data engine: ask for data in plain words and get structured rows with a source URL for each value, through the workspace, the API or the MCP server. Sign up and the first $2 of credit is on us, no card.

## Cite

SpecStream SAS (2026). FDA 510(k) Predicate Devices and Testing Standards (2026). Zenodo. DOI 10.5281/zenodo.24816789, https://zenodo.org/records/24816789
