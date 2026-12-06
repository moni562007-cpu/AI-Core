\# Day 2 – Support-Ticket Classifier



\## Objective

Test an AI support-ticket classifier using Zero-Shot, Few-Shot, and JSON prompting techniques.



\## Test Tickets

Five fictional support tickets were created with expected labels:



1\. Double billing and login issue – Billing

2\. Password reset email not received – Account Access

3\. Shipping address change – Needs Review

4\. Credit card declined – Billing

5\. General help request – Needs Review



\## Prompting Techniques



\### 1. Zero-Shot Prompting

Classifies tickets without examples.



\### 2. Few-Shot Prompting

Classifies tickets using three examples.



\### 3. JSON Template Prompting

Returns classification results in JSON format.



\## Results



| Test Method | Score |

|---|---|

| Zero-Shot | 5/5 |

| Few-Shot | 5/5 |

| Valid JSON | 5/5 |



\## Limitation



Vulnerability to Prompt Injection \& Format Drift.



Untrusted ticket text may contain instructions that attempt to override classification rules. The model may also return unexpected output formats.



\## Files



\- day2\_classifier.py – Python source code

\- output.txt – Execution results

\- README.md – Assignment documentation



\## Conclusion



All five fictional tickets were classified correctly using Zero-Shot and Few-Shot prompting. All five JSON responses were valid.

