

\# Day 11 – CareVoice Evaluation Report



\## 1. Project Overview



CareVoice is a document-based question-answering system built using Retrieval-Augmented Generation (RAG). It uses hybrid search to retrieve relevant information from the Hospital Infection Control Manual and Gemini to generate answers.



\## 2. Golden Dataset



\- Total questions: 30

\- Dataset file: `golden\_set.csv`

\- Source document: Hospital Infection Control Manual

\- Generated answers file: `eval\_results.csv`

\- All 30 questions received generated answers.



\## 3. Evaluation Metrics



RAGAS was selected to evaluate the quality of the RAG system using three metrics:



| Metric | Purpose |

|---|---|

| Faithfulness | Checks whether answers are supported by retrieved documents. |

| Answer Relevancy | Checks whether answers are relevant to the questions. |

| Context Precision | Checks whether retrieved information is relevant to the expected answer. |



\## 4. Evaluation Status



RAGAS evaluation was attempted using Gemini as the evaluator. However, the evaluation was interrupted because the API calls took too long.



No valid RAGAS scores were saved. Therefore, numerical metric scores and the weakest metric are not yet available.



\## 5. Observations



The RAG pipeline successfully retrieved information from the Hospital Infection Control Manual and generated an answer with source and page citations.



Langfuse tracing was integrated successfully. The CareVoice RAG trace was visible in the Langfuse dashboard.



\## 6. Weakness and Proposed Improvement



The main evaluation limitation is the lack of completed RAGAS scores. Without these scores, the weakest metric cannot be identified reliably.



Proposed fix: Optimize the evaluation process by scoring a smaller representative dataset, reducing unnecessary API calls, and saving results after each successful evaluation.



\## 7. Conclusion



Day 11 improved the CareVoice project by adding a 30-question golden dataset, generating answers for all questions, integrating Langfuse tracing, and attempting automated RAG evaluation. Further work is required to complete RAGAS scoring and identify the weakest metric.



