from pathlib import Path

print("STARTING...")

content = r'''# STA281 — Statistical Methods and Probability | OBE Project

SOUTHEAST UNIVERSITY  
School of Engineering  
Department of Computer Science and Engineering  
B.Sc. in Computer Science and Engineering

OUTCOME-BASED EDUCATION (OBE)  
COMPLEX ENGINEERING PROBLEM / PROJECT

PROJECT TITLE  
Statistical Analysis and Probabilistic Modeling of a Real-World Dataset

| Course Information | Details |
|---|---|
| Course Code | STA281 |
| Course Title | Statistical Methods & Probability |
| BNQF Course Code | 0542-3103 |
| Credit Hours | 3.0 |
| Program | B.Sc. in Computer Science and Engineering |
| Project Type | Group Project — Complex Engineering Problem (CEP) |
| Group Size | 3–4 students |
| Course Teacher | Shifat Ahmed |
| Semester | Fall 2026 |

Department of Computer Science and Engineering  
Southeast University | Department of Computer Science and Engineering

---

## 1. Introduction and Rationale

This project operationalizes the theoretical content of STA281 – Statistical Methods & Probability through a semester-long, data-driven investigation. Students work in groups to select a real-world dataset and apply descriptive statistics, probability concepts, probability distributions, correlation, regression, estimation, and hypothesis testing.

The project is organized into cumulative phases aligned with the official 13-week tentative lecture plan of STA281. Each phase builds on the previous phase and requires students to make appropriate analytical choices, explain assumptions, interpret statistical results, and communicate evidence-based conclusions in an applied context.

## 2. Course Information

| Item | Details |
|---|---|
| Course Code | STA281 |
| Course Title | Statistical Methods & Probability |
| Credit Hours | 3.0 |
| Department | Computer Science and Engineering (CSE) |
| Group Size | 3–4 students per group |
| Duration | Full semester; aligned with the official 13-week tentative lecture plan |

## 3. Course Learning Outcomes (CLOs)

The project is designed to assess the four approved Course Learning Outcomes stated in the STA281 Fall 2026 course outline.

| CLO | Approved Course Learning Outcome | PLO | Bloom's Level | BNQF Domain | SDG |
|---|---|---|---|---|---|
| CLO1 | Explain the fundamental concepts of probability, statistics, data representation, and descriptive statistical measures used in engineering and computing applications. | PLO1 | C2 | FS.1 | SDG 4 |
| CLO2 | Apply probability principles, probability distributions, and statistical techniques to solve engineering and computational problems using appropriate analytical methods. | PLO2 | C3 | FS.2 | SDG 4 |
| CLO3 | Apply estimation, hypothesis testing, correlation, and regression techniques to analyze engineering and computational data. | PLO4 | C3 | FS.3 | SDG 4 |
| CLO4 | Analyze datasets and interpret statistical results to draw meaningful conclusions for engineering and data-driven applications. | PLO5 | C4 | TS.2 | SDG 4 |

### 3.1 CLO-PLO Mapping

| CLO | PLO1 | PLO2 | PLO3 | PLO4 | PLO5 | PLO6 | PLO7 | PLO8 | PLO9 | PLO10 | PLO11 | PLO12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CLO1 | ✓ |  |  |  |  |  |  |  |  |  |  |  |
| CLO2 |  | ✓ |  |  |  |  |  |  |  |  |  |  |
| CLO3 |  |  |  | ✓ |  |  |  |  |  |  |  |  |
| CLO4 |  |  |  |  | ✓ |  |  |  |  |  |  |  |

PLO labels follow the mapping provided in the official STA281 course outline. The project assesses the CLOs through phase submissions, the final technical report, presentation, and individual viva.

## 4. Knowledge Profile (WK) Mapping

The following mapping is retained as a project-level indication of the knowledge areas engaged. The primary knowledge base is mathematics, statistics, and computer/information science.

| ID | Knowledge Profile Area | Relevance to STA281 / This Project |
|---|---|---|
| WK1 | Natural sciences | Not a central knowledge area for this mathematics/statistics course. |
| WK2 | Mathematics, numerical analysis, statistics, and computer/information science | Directly and centrally applicable: the project uses descriptive statistics, probability, distributions, estimation, and hypothesis testing. |
| WK3 | Engineering fundamentals | Statistical reasoning supports data-driven analysis and decision-making in engineering and computing contexts. |
| WK4 | Engineering specialist knowledge | Not a central focus; the project applies discipline-independent statistical methods. |
| WK5 | Engineering design | Not directly assessed as a design activity. |
| WK6 | Engineering practice (technology) | Computational tools may support analysis, but technology practice is not the primary learning focus. |
| WK7 | Engineering and society, ethics, and impact | Addressed through interpretation of findings, consideration of consequences, and responsible use of data. |
| WK8 | Engagement with research literature | Addressed through dataset documentation and appropriate use of statistical references. |
| WK9 | Ethics, inclusive behavior, and conduct | Addressed through citation, academic integrity, and anonymization of personally identifiable information. |

Southeast University | Department of Computer Science and Engineering

## 5. Project Statement

Select a real-world dataset relevant to a field of interest (e.g., health, business, sports, social media, environment, or academic performance). The dataset must contain at least one categorical variable and at least two quantitative variables. As a group, conduct a statistical investigation of the dataset, beginning with data description and visualization, progressing through probability and probability distributions, and concluding with estimation, hypothesis testing, correlation, and regression analysis as appropriate to the selected data. State a clear research question or claim, explain the methods used, interpret the findings, and discuss their practical implications in a technical report and presentation suitable for a non-technical decision-maker.

## 6. Complex Engineering Problem (CEP) Attributes Addressed (WP1-WP7)

| ID | Characteristic | How This Project Addresses It |
|---|---|---|
| WP1 | Depth of knowledge required | Requires integrated use of descriptive statistics, probability, random variables, probability distributions, correlation, regression, estimation, and statistical inference. |
| WP2 | Range of conflicting requirements | Students must consider data quality, sample size, method assumptions, and the difference between statistical evidence and practical relevance. |
| WP3 | Depth of analysis required | The investigation follows a multi-stage process; choices made during data classification and exploration influence later analysis and conclusions. |
| WP4 | Familiarity of issues | Each group selects its own dataset and research question, so variables, patterns, and data limitations must be examined rather than assumed. |
| WP5 | Extent of applicable codes / standards | Students must follow statistical reporting conventions, cite data sources, and observe ethical data-handling practices. |
| WP6 | Stakeholder involvement and conflicting requirements | Findings must be communicated accurately to technical evaluators and interpreted in a way that a non-technical stakeholder can understand. |
| WP7 | Interdependence | Data selection, classification, descriptive analysis, probability modeling, and inference are connected; errors in earlier stages can affect later conclusions. |

## 7. Complex Engineering Activity (CEA) Attributes Addressed (EA1–EA5)

| ID | Characteristic | How This Project Addresses It |
|---|---|---|
| EA1 | Range of resources | Requires a real-world dataset, statistical/computational tools such as Python, R, Excel, or SPSS, and course/reference materials. |
| EA2 | Level of interaction | Groups of 3-4 students coordinate tasks, discuss analytical choices, and prepare a shared report and presentation. |
| EA3 | Innovativeness | Groups select different datasets and develop their own research questions, visualizations, and analysis plans. |
| EA4 | Consequences for society and environment | Students discuss how statistical conclusions could inform decisions in the selected application context and the implications of incorrect interpretation. |
| EA5 | Familiarity | Students apply familiar statistical methods to a self-selected dataset in an integrated, end-to-end investigation. |

## 8. Project Objectives

- Identify and classify variables, populations, samples, and experimental units in a real-world dataset.
- Apply descriptive statistical measures and suitable graphical methods to summarize data.
- Use probability concepts, conditional probability, and Bayes' theorem in a context related to the selected dataset.
- Represent uncertainty using random variables and appropriate discrete or continuous probability distributions.
Calculate and interpret expectation, variance, and relevant probabilities for a selected random variable.
- Apply correlation and simple linear regression to investigate relationships between quantitative variables.
- Construct point estimates and confidence intervals for selected population parameters.
- Formulate and conduct suitable hypothesis tests, then interpret the results in context.
- Communicate findings, limitations, and practical implications clearly and ethically.

Southeast University | Department of Computer Science and Engineering

## 9. Project Phases and Task Breakdown

The project consists of four cumulative phases. The week references below follow the official STA281 tentative lecture plan (Weeks 1–13), rather than treating lecture numbers as weeks.

| Phase / Timing | Focus Area | Required Tasks | Related CLOs |
|---|---|---|---|
| Phase 1 Weeks 1-3 | Dataset selection and descriptive statistics | Select a dataset with at least one categorical and two quantitative variables. Identify the population, sample, experimental unit, and variable types. Prepare frequency and relative-frequency tables and suitable charts (bar chart, pie chart, histogram, frequency polygon, or ogive as appropriate). Calculate measures of central tendency and dispersion, quartiles, percentiles, z-scores, and the five-number summary; prepare and interpret a box plot. | CLO1, CLO4 |
| Phase 2 Weeks 4-6 | Correlation, regression, and foundations of probability | Calculate covariance and the correlation coefficient for two quantitative variables. Fit and interpret a simple least-squares linear regression model. Define sample spaces and events relevant to the dataset context. Apply probability rules, counting principles where relevant, conditional probability, independence, and Bayes' theorem to a contextual problem. | CLO2, CLO3, CLO4 |
| Phase 3 Weeks 7-10 | Random variables and probability distributions | Identify a suitable discrete or continuous random variable. Describe an appropriate probability distribution (Bernoulli, Binomial, Poisson, Geometric, Uniform, Exponential, or Normal, as appropriate). Calculate probabilities, expectation, and variance. Use the standard normal distribution where appropriate. Demonstrate the Central Limit Theorem or sampling-distribution behavior using repeated samples, and explain the result. | CLO2, CLO4 |
| Phase 4 Weeks 11-13 | Estimation, confidence intervals, hypothesis testing, and integrated interpretation | Calculate point estimates and confidence intervals for a parameter of interest. Formulate null and alternative hypotheses for a meaningful claim. Select and conduct an appropriate one-sample and, where the dataset supports it, two-sample test using methods covered in the course (z-test, t-test, or proportion test). State the significance level, report the test statistic and p-value, and interpret the decision in context. Integrate findings from earlier phases and discuss limitations and practical implications. | CLO3, CLO4 |

### 9.1 Alignment with the Official Weekly Teaching Plan

| Official Week | Relevant Course Topics | Project Connection |
|---|---|---|
| Week 1 | Course introduction; statistics, population, sample, variables, data types | Dataset context, population/sample, and variable classification |
| Week 2 | Data collection, sampling, frequency distributions, graphical presentation | Dataset sourcing, frequency tables, and charts |
| Week 3 | Descriptive statistics, quartiles, percentiles, box plots, z-scores | Descriptive analysis and interpretation |
| Week 4 | Covariance, correlation, simple linear regression, least squares | Relationship analysis |
| Week 5 | Sample space, events, counting, probability rules | Probability model and event calculations |
| Week 6 | Conditional probability, independence, Bayes' theorem; review | Conditional probability and Bayes' theorem |
| Week 7 | Random variables, expectation, variance | Random-variable analysis |
| Week 8 | Bernoulli, Binomial, Poisson, Geometric distributions | Discrete distribution selection and calculations |
| Week 9 | Uniform, Exponential, Normal, standard normal distribution | Continuous distribution analysis |
| Week 10 | Central Limit Theorem, Law of Large Numbers, sampling distributions | Sampling demonstration and explanation |
| Week 11 | Point estimation, maximum likelihood estimation, confidence intervals | Parameter estimation and interval estimation |
| Week 12 | z-test, t-test, proportion test, one- and two-sample testing | Hypothesis testing and interpretation |
| Week 13 | Comprehensive review, problem-solving, presentation/viva | Final report, presentation, and viva |

Southeast University | Department of Computer Science and Engineering

## 10. Deliverables

- A written technical report containing the research question, dataset description, variable classification, methodology, analysis, results, interpretation, limitations, and conclusion.
- All computational work (Python/R notebook, Excel/SPSS file, or equivalent), with clearly commented code or transparent formulas.
- A 10–12 slide presentation summarizing the problem, dataset, methods, key findings, and recommendations.
- A group-contribution statement identifying each member's specific responsibilities.
- Dataset source citation and, where applicable, a statement describing data cleaning and anonymization.

## 11. Assessment Rubric

The project report and group work will be assessed out of 20 marks. The individual viva-voce will be assessed separately out of 5 marks.

| Assessment Component | Weight | Marks (out of 20) | Primary CLO Alignment |
|---|---|---|---|
| Dataset selection, variable classification, and problem framing | 10% | 2 | CLO1, CLO4 |
| Descriptive statistics and data visualization (Phase 1) | 15% | 3 | CLO1, CLO4 |
| Probability, correlation, and regression fundamentals (Phase 2) | 15% | 3 | CLO2, CLO3, CLO4 |
| Random variables and probability distributions (Phase 3) | 20% | 4 | CLO2, CLO4 |
| Estimation, confidence intervals, and hypothesis testing (Phase 4) | 25% | 5 | CLO3, CLO4 |
| Technical report writing, interpretation, and communication | 15% | 3 | CLO4 |
| Project Total | 100% | 20 | CLO1–CLO4 |

| Individual Assessment Component | Marks |
|---|---|
| Viva-Voce Examination (individual, based on the submitted project) | 5 |
| Grand Total (Project + Viva) | 25 |

### 11.1 Performance Criteria for Assessment

| Criterion | Expected evidence of achievement |
|---|---|
| Accuracy and appropriateness | Correct selection and application of statistical methods; accurate calculations and visualizations. |
| Reasoning and justification | Clear explanation of why a method, distribution, or test is suitable and what assumptions apply. |
| Interpretation | Meaningful interpretation of numerical results in relation to the research question and dataset context. |
| Communication | Organized report and presentation, appropriate statistical terminology, and clear explanation for non-technical readers. |
| Individual understanding | Each student can explain the group's dataset, methods, calculations, findings, and personal contribution during the viva. |

## 12. Submission Guidelines

- Students will work in assigned groups of 3–4. Each phase must be submitted by the deadline announced by the course teacher through the course learning-management system.
- Phase 1–3 submissions are formative and will receive feedback. Their assessed components contribute to the final project rubric. Phase 4 and the final report/presentation complete the summative assessment.
- All datasets must be properly cited. Personally identifiable information must be anonymized before analysis or submission.
- Each group must retain its original dataset source and computational files so that results can be checked if required.
- Plagiarism, including unattributed reuse of text, analysis, code, or another group's dataset framing, will be handled under the university/department academic-integrity policy.
- All group members are expected to understand the overall analysis and their own contributions. Individual understanding will be checked through viva-voce.

Southeast University | Department of Computer Science and Engineering

## 13. Expected Learning Outcomes on Completion

On successful completion of this project, students should be able to explain fundamental statistical concepts, apply probability and distribution methods, use correlation, regression, estimation, and hypothesis testing techniques, and analyze real-world datasets to interpret results and draw evidence-based conclusions. The project is intended to provide evidence of achievement of CLO1, CLO2, CLO3, and CLO4 of STA281.

## 14. Notional Hours and Course Workload

The course outline specifies 120 total notional hours. The project is completed as part of the course learning activities and should be planned within the overall student learning time.

| Activity Type | Notional Hours (Course Outline) |
|---|---|
| Face-to-Face Lectures | 39 |
| Tutorials / Problem Solving | 12 |
| Assignments & Quizzes | 20 |
| Self-Study & Preparation | 37 |
| Midterm & Final Exam Preparation | 12 |
| Total Notional Hours | 120 |

## 15. Approval

| Course Teacher | Module Leader | Head of the Department |
|---|---|---|
| Shifat Ahmed | Md. Shohel Babu | Mr. Shahriar Manzoor |
| Date: ____ | Date: ____ | Date: ____ |

Southeast University | Department of Computer Science and Engineering
'''

out_file = Path(__file__).resolve().parent / "STA281_Full_Report_Sections_1_to_15.md"
out_file.write_text(content, encoding="utf-8")

print("SUCCESS! File created at:")
print(out_file)