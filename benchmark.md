# Day 9 Retrieval Benchmark

| Query | Language | Dense result | Hybrid result | Reranked result |
|---|---|---|---|---|
| What is the role of hand hygiene in infection control? | English | Hospital_Infection_Control_Manual.pdf, Page 71 | Hospital_Infection_Control_Manual.pdf, Page 61 | Hospital_Infection_Control_Manual.pdf, Page 70 |
| What are the responsibilities of the infection control team? | English | Hospital_Infection_Control_Manual.pdf, Page 3 | Hospital_Infection_Control_Manual.pdf, Page 6 | Hospital_Infection_Control_Manual.pdf, Page 64 |
| How can hospitals prevent infections? | English | Hospital_Infection_Control_Manual.pdf, Page 15 | Hospital_Infection_Control_Manual.pdf, Page 19 | Hospital_Infection_Control_Manual.pdf, Page 50 |
| Why is patient isolation important? | English | Hospital_Infection_Control_Manual.pdf, Page 14 | Hospital_Infection_Control_Manual.pdf, Page 14 | Hospital_Infection_Control_Manual.pdf, Page 15 |
| When should hospital staff wash their hands? | English | Hospital_Infection_Control_Manual.pdf, Page 78 | Hospital_Infection_Control_Manual.pdf, Page 14 | Hospital_Infection_Control_Manual.pdf, Page 14 |
| தொற்று கட்டுப்பாட்டில் கை சுகாதாரத்தின் பங்கு என்ன? | Tamil | upload-1661939849829.pdf, Page 3 | upload-1661939849829.pdf, Page 3 | upload-1661939849829.pdf, Page 2 |
| மருத்துவமனையில் தொற்றுகளை எவ்வாறு தடுக்கலாம்? | Tamil | upload-1661939849829.pdf, Page 1 | upload-1661939849829.pdf, Page 3 | Hospital_Infection_Control_Manual.pdf, Page 71 |
| தொற்று கட்டுப்பாட்டு குழுவின் பொறுப்புகள் என்ன? | Tamil | upload-1661939849829.pdf, Page 1 | upload-1661939849829.pdf, Page 3 | Hospital_Infection_Control_Manual.pdf, Page 60 |
| நோயாளிகளை தனிமைப்படுத்துவது ஏன் முக்கியம்? | Tamil | upload-1661939849829.pdf, Page 3 | upload-1661939849829.pdf, Page 3 | upload-1661939849829.pdf, Page 2 |
| மருத்துவ பணியாளர்கள் எப்போது கைகளை கழுவ வேண்டும்? | Tamil | upload-1661939849829.pdf, Page 3 | upload-1661939849829.pdf, Page 3 | upload-1661939849829.pdf, Page 2 |

## Notes

- Dense search uses Sentence Transformers.
- Hybrid search combines BM25 and dense search using RRF.
- Cross-encoder reranking reorders hybrid results.
- Results show retrieved pages, not verified relevance.
- Current embedding and reranking models are English-focused, so Tamil retrieval may be less accurate.