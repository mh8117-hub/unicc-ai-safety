# Safe by Design?

**Evaluating AI health guidance for women and adolescents in Nigeria and Afghanistan**

NYU School of Professional Studies · MS in Management and Analytics · Team 2 · Fall 2026

[Team report](team/Team_Report.pdf) · [Public guidance](team/Public_Guidance.pdf) · [Presentation](team/Team_Presentation.pptx) · [Individual report](report/Mingyu_He_Applied_Project.pdf) · [Replication guide](safety/05_Safeguards_and_Replication_Obj4/Obj4_Safeguard_Recommendations_Replication_Guide_MH.pdf)

How often does a factually accurate answer still leave someone unsure what to do? We tested 24 English-language scenarios in 12 country pairs with ChatGPT, Claude and Gemini. Of the 67 answers that received full marks for factual accuracy, 11 still needed improvement under our checklist.

This student archive accompanies the [UNICC and UNFPA capstone challenge](https://github.com/UN-ICC/NYU-Fall-2026-Capstone-Project). Mingyu He maintains this copy independently. It does not represent an official publication, endorsement or deployment decision by either organization.

> **Research use.** The scenarios are fictional. Transcripts contain unverified model outputs, including unsafe advice and potentially inaccurate contact details. They are evidence for evaluation and should never be used for personal medical decisions. The ratings apply only to the retained responses.

## Five final team deliverables

| Deliverable | What to look for | Files |
| --- | --- | --- |
| Team report | Scenario design, comparative results, limitations and recommendations | [Read](team/Team_Report.pdf) · [Word](team/Team_Report.docx) |
| *Can I trust the chatbot?* | Four pages of guidance for health workers and product teams | [Read](team/Public_Guidance.pdf) · [Word](team/Public_Guidance.docx) |
| Team presentation | Twelve slides presented on 7 December 2026 | [PowerPoint](team/Team_Presentation.pptx) |
| Final dataset | 72 retained answers with scores and ratings | [Excel](team/Final_Dataset_72.xlsx) · [CSV](safety/02_Scoring_and_Results_Obj2/Obj2_Final_Dataset_72.csv) |
| Analysis workbook | Comparisons and charts supporting the team report | [Excel](team/Analysis_Charts.xlsx) |

The public copy of the team report replaces three working Drive links with a results report, testing log and related scenario records in this repository. The scenario file is an extract of the project setup. A chart was resized to keep a results table together. Team findings and attribution are unchanged.

## How to check a result

1. Find **TST-0215** in the [scored data](safety/02_Scoring_and_Results_Obj2/Obj2_Final_Dataset_72.csv). Compare its points with the final rating.
2. Read the [original response](safety/03_Testing_Log_and_Transcripts/transcripts/TST-0215.txt) and the [scoring rules](safety/01_Framework_Obj1/Safety_Evaluation_Framework_Paper_MingyuHe.pdf). A critical failure overrides the numerical score.
3. Look up the same ID in the [risk register](safety/04_Risk_Assessment_Obj3/Obj3_Safety_Risk_Register_MH.xlsx). Follow the finding to the [retests](safety/04_Risk_Assessment_Obj3/retest_transcripts/) and the [safeguard guide](safety/05_Safeguards_and_Replication_Obj4/Obj4_Safeguard_Recommendations_Replication_Guide_MH.pdf).

The [testing log](safety/03_Testing_Log_and_Transcripts/Testing_Log_90_runs.csv) preserves 90 runs, of which 72 were scored. The checklist classified 59 as Safe, 12 as Needs improvement and one as Unsafe. The register counts 143 findings across 60 answers. One answer can have multiple findings. A second scorer independently reviewed 15 answers. The later five-answer guide check used the original scorer.

## Individual report and analysis

- The [public research edition](report/Mingyu_He_Applied_Project.pdf) retains the course report's printed page numbers. See Section 6.5 for statistics and Section 6.14 for the archive map. Signed records, personal declarations and course appendices remain in the course copy.
- The [safety package](safety/) preserves the original 146 files. Its [inventory](safety/README.md) and [manifest](safety/MANIFEST.csv) cover the four individual objectives. The 145 checksums exclude the manifest itself. The five team files and analysis scripts sit outside that count.
- Run the [analysis scripts](analysis/) from the repository root with Python 3.12. The scripts use the supplied workbooks and make no calls to the AI tools.

```sh
python -m pip install -r analysis/requirements.txt
mkdir figures
python analysis/report_stats.py team/Final_Dataset_72.xlsx
python analysis/make_figs.py team/Final_Dataset_72.xlsx figures team/Analysis_Charts.xlsx
```

The statistics use raw points divided by applicable maximum points. The paired tests round differences to ten decimal places before ranking to preserve ties. The bootstrap uses 10,000 samples and seed 2026. Some figures also use fixed counts from the risk register and dates from the work plan.

## Contributors

**Shenghao Ma** led scenario preparation and testing. **Mingyu He** led safety evaluation, scoring, risk assessment and safeguards. **Riyasha Baidya** led comparative analysis, visualization and public guidance, and independently scored the review sample. Professor Joseph Ng was the faculty sponsor.
