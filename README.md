# Accent-Specific Evaluation of Pretrained Whisper

A reproducible, exploratory zero-shot automatic speech recognition benchmark with a phonetic error-analysis component.

**Status:** quantitative benchmark completed (150 recordings, 72.2 minutes of speech); corrected aggregate results are included. Listening-based phonetic review remains pending. The notebook is provided without execution outputs to avoid redistributing recordings and speaker information.

## Benchmark results

Overall WER: **8.43%**; overall CER: **5.35%**.

| L1 background | N | WER (%) | CER (%) | WER 95% bootstrap interval (%) |
|---|---:|---:|---:|---:|
| English | 25 | 2.90 | 1.77 | 1.68–4.41 |
| French | 25 | 6.61 | 4.32 | 4.81–8.52 |
| Arabic | 25 | 8.81 | 5.41 | 6.26–11.59 |
| Korean | 25 | 10.09 | 6.12 | 7.19–12.87 |
| Spanish | 25 | 10.78 | 6.68 | 6.78–15.42 |
| Mandarin | 25 | 11.36 | 7.77 | 8.58–14.44 |

![WER and CER by L1 background](results/accent_error_rates.png)

All five non-English-L1 groups showed higher observed WER than the English-L1 group in this sample (2.3–3.9 times the baseline). The non-English-L1 intervals overlap; these are descriptive comparisons, not significance tests or causal evidence. Substitutions were the largest component of WER in every group.

### Scoring refinement

The initial scoring treated single-digit numerals and their spelled-out equivalents as different words. Corrected scoring verbalizes standalone single digits and excludes spaces for CER. The original predictions were rescored without repeating inference. The published notebook incorporates this corrected normalization from the start. See [full findings](results/findings.md), [error composition](results/word_error_types.png), and [run metadata](results/run_metadata.json).

## Research design

- Model: `openai/whisper-base.en` through Hugging Face Transformers (frozen weights, greedy decoding).
- Dataset: Speech Accent Archive, Kaggle version 2 snapshot (one shared English reading passage).
- Target: 150 different speakers, 25 each from English, Arabic, Mandarin, Spanish, French and Korean L1 backgrounds.
- Metrics: normalized word error rate (WER; standalone single digits converted to words), character error rate (CER, excluding spaces), substitution/deletion/insertion rates, 95% speaker-bootstrap intervals, and WER gaps relative to English L1.
- Qualitative review: up to three error-bearing speakers per group; inspect audio and alignment, annotate potential phonetic mechanisms and alternative explanations.

The groups are L1 backgrounds rather than directly observed accent categories. The study is descriptive, not a causal test of accent or a general fairness certification. The same passage makes lexical content more comparable, but proficiency, recording quality, age of acquisition and other factors are uncontrolled. Pretraining overlap is unknown.

## Run in Google Colab (recommended)

1. Open <https://colab.research.google.com/> and upload `accent_whisper_evaluation.ipynb`.
2. Select **Runtime → Change runtime type → GPU**.
3. Run cells in sequence. The notebook installs Python dependencies, downloads the Kaggle dataset, resolves the official reference text, downloads Whisper, samples speakers and generates transcriptions. If the Kaggle download requires authentication or fails, manually download the version 2 dataset from <https://www.kaggle.com/datasets/rtatman/speech-accent-archive/versions/2>, extract it, and set `DATA_ROOT` in the configuration cell. If the archive page cannot be accessed, copy the official elicitation paragraph into a local UTF-8 text file and set `REFERENCE_FILE`.
4. Complete the listening-based error review in `local_outputs/phonetic_review_<run_id>_digitnorm_v2.csv`. Colab files are temporary; download them before disconnecting. A local copy of the notebook's outputs can resume inference if `local_outputs/` is preserved and settings match.
5. Download the aggregate `results/` files and update `PHONETIC_FINDINGS.md` using your verified observations.
6. Clear all notebook outputs before publication (some cells display speaker IDs, transcripts, or embedded audio). Publish the clean notebook alongside the aggregate plots and findings instead.

For quick iteration, use the default full design; for a smoke run, use a separate scratch copy with fewer groups/recordings and adjust the size assertion. Do not present smoke-run results as the full study.

## Run locally

Python 3.10–3.12, a working internet connection and FFmpeg are required. A GPU is optional; CPU inference is supported. FFmpeg on macOS: `brew install ffmpeg`; Ubuntu: `sudo apt-get install ffmpeg`.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests
jupyter lab accent_whisper_evaluation.ipynb
```

Skip the notebook installation cell if the environment is already set up. On Colab, use the preinstalled compatible PyTorch. Runtime depends on hardware and download speeds. For local macOS runs the supplied configuration uses CPU, not MPS.

## Outputs

| File | Content |
|---|---|
| `results/accent_metrics.csv` | Aggregate metrics and bootstrap intervals |
| `results/accent_error_rates.png` | WER and CER comparison |
| `results/word_error_types.png` | Composition of WER |
| `results/findings.md` | Automatically generated numerical findings |
| `results/run_metadata.json` | Model revision, settings and dataset metadata fingerprint |
| `PHONETIC_FINDINGS.md` | Manual qualitative findings template |
| `local_outputs/` | Private sample manifest, predictions, scores, alignments and review sheet |

Aggregate result files are generated only when the full run succeeds. The corrected notebook uses the same model revision as the original run. The supplied aggregate files are from the completed inference run and corrected rescoring. Update the manual review status only after listening and documenting the evidence. Keep the private sample manifest for replication, subject to the dataset terms; do not publish it by default.

## Data attribution and publication

- Weinberger, S., & Kelley, M. C. *Speech Accent Archive*. George Mason University. <https://accent.gmu.edu/about/>. Official downloads: <https://accent.gmu.edu/download/>.
- Kaggle snapshot: Rachael Tatman, *Speech Accent Archive*. <https://www.kaggle.com/datasets/rtatman/speech-accent-archive>. The Kaggle listing identifies a CC BY-NC-SA 2.0 license; the current GMU archive identifies CC BY-NC-SA 4.0. Review the applicable terms for the snapshot and any derivative data before publication. This is a noncommercial research/educational demonstration; seek permission before commercial use or any use outside those terms. Do not upload recordings, full passage/transcripts, speaker metadata, or embedded audio.
- Radford, A., et al. (2022). *Robust Speech Recognition via Large-Scale Weak Supervision*. <https://arxiv.org/abs/2212.04356>. Model: <https://huggingface.co/openai/whisper-base.en>.
- JiWER: <https://github.com/jitsi/jiwer>.

## Publish to GitHub

Create an empty repository called `whisper-accent-evaluation` in your account. From this folder, after checking the results:

```bash
python clear_notebook_outputs.py
python -m unittest discover -s tests
git init
git add README.md accent_whisper_evaluation.ipynb requirements.txt tests/ .gitignore clear_notebook_outputs.py PHONETIC_FINDINGS.md results/
git status
git commit -m "Add reproducible Whisper accent evaluation"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/whisper-accent-evaluation.git
git push -u origin main
```

Alternatively, use **Add file → Upload files** in GitHub. Do not upload `local_outputs`, datasets or model weights. The quantitative benchmark can be published now; label the qualitative component as pending until it has been completed.
