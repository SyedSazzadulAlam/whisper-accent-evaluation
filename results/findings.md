# Measured benchmark findings

Model: `openai/whisper-base.en` (commit `911407f4214e0e1d82085af863093ec0b66f9cd6`).
150 speakers; 25 per L1; 72.2 minutes of speech.
Overall balanced-sample WER: **8.43%**; CER: **5.35%**.

| L1 | N | WER (%) | CER (%) | WER gap vs English (pp) |
|---|---:|---:|---:|---:|
| English | 25 | 2.90 | 1.77 | +0.00 |
| Arabic | 25 | 8.81 | 5.41 | +5.91 |
| Mandarin | 25 | 11.36 | 7.77 | +8.46 |
| Spanish | 25 | 10.78 | 6.68 | +7.88 |
| French | 25 | 6.61 | 4.32 | +3.71 |
| Korean | 25 | 10.09 | 6.12 | +7.19 |

In this sample, the highest observed WER was Mandarin (11.36%) and the lowest was English (2.90%). The English-L1 comparison was 2.90%. Ties, if any, should be read from the table.

![Error rates](accent_error_rates.png)

![Word error composition](word_error_types.png)

## Interpretation limits
One shared read passage; L1 is only a proxy for accent; speaker proficiency, age, recording conditions and exposure are not controlled. Pretraining overlap is unknown. Rates use the intended passage, so reader deviations can contribute. Bootstrap intervals are descriptive, and no statistical significance or causal claim is made.

## Phonetic review
Manual review is separate; no phonetic conclusions are generated automatically. See `../PHONETIC_FINDINGS.md` after completing the audio review.

Data: Speech Accent Archive, George Mason University (Weinberger & Kelley), Kaggle snapshot by Rachael Tatman. See repository README for sources and licensing.
