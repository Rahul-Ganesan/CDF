# Model Card: Mistral 7B Instruct (v0.2)

## Model Details

- **Model name:** Mistral-7B-Instruct-v0.2
- **Developer:** Mistral AI
- **Release date:** Base model September 2023; Instruct v0.2 December 2023
- **Model type:** Decoder-only transformer language model, instruction-tuned
- **Parameters:** ~7.3 billion
- **Architecture highlights:**
  - Grouped-Query Attention (GQA) for faster inference
  - Sliding Window Attention (SWA, 4,096-token window) in the base v0.1 model; v0.2 removes SWA in favor of a full 32k context window
  - Rope theta = 1e6, vocabulary of 32,000 tokens (SentencePiece BPE)
- **Context length:** 32,768 tokens (v0.2)
- **License:** Apache 2.0 (permissive, commercial use allowed)
- **Paper:** Jiang et al., *"Mistral 7B"*, arXiv:2310.06825
- **Weights:** Available on Hugging Face at `mistralai/Mistral-7B-Instruct-v0.2`

## Intended Use

- **Primary uses:** Chat assistants, instruction following, summarization, question answering, text generation, code assistance, and as a base for further fine-tuning (RLHF/DPO, domain adaptation).
- **Primary users:** Researchers, developers, and companies building LLM applications, especially those needing a permissively licensed model that runs on a single consumer/prosumer GPU (fits in ~16 GB at fp16, less when quantized).
- **Out-of-scope uses:**
  - High-stakes decision-making (medical, legal, financial advice) without human review
  - Generating factual content without verification — the model hallucinates
  - Any use violating applicable law or generating harassment, disinformation, or malware
  - The instruct model was released **without a built-in moderation layer**; deployments exposed to end users should add their own safety filtering (e.g., a system-prompt guardrail or an external classifier)

## Training Data

Mistral AI has not publicly disclosed the composition of the pretraining corpus. It is described only as a large corpus of publicly available web-scale text and code. The instruct variant was fine-tuned on publicly available instruction/conversation datasets. This opacity itself is a documented limitation: users cannot audit the data for copyright status, demographic representation, or contamination with evaluation benchmarks.

## Limitations and Biases

- **Undisclosed training data:** Bias and contamination cannot be independently audited.
- **Hallucination:** Confidently produces false facts, fabricated citations, and incorrect code; accuracy degrades on long-tail knowledge and post-2023 events (fixed knowledge cutoff).
- **Language skew:** Trained predominantly on English; quality drops substantially in low-resource languages.
- **Social biases:** Like other web-trained LLMs, it reflects stereotypes present in web text (gender, race, religion, nationality). Community evaluations on benchmarks such as BBQ and BOLD show measurable bias, comparable to other 7B-class models.
- **No native moderation:** The v0.2 instruct model will comply with many harmful requests unless a system prompt or external guardrail is applied. Mistral AI provides a recommended self-reflection/guardrail prompt for this purpose.
- **Reasoning ceiling:** As a 7B model it underperforms larger models on multi-step math, complex reasoning, and long-horizon planning.
- **Prompt sensitivity:** Output quality varies significantly with the exact instruction format; it expects the `[INST] ... [/INST]` chat template.

## Ethical Considerations

- **Dual use:** The model can draft persuasive text at scale, enabling spam, phishing, or disinformation. Deployers should rate-limit, watermark where feasible, and monitor abuse.
- **Safety responsibility shifts to the deployer:** Because no alignment/moderation layer ships with the weights, anyone exposing the model to end users bears responsibility for safety filtering and red-teaming their specific application.
- **Privacy:** Web-scale training data may contain personal information; the model can occasionally regurgitate memorized text. Avoid using it to infer or reconstruct personal data.
- **Fairness in deployment:** Because of measured social biases, uses affecting people (hiring, lending, moderation of user content) require bias evaluation on the deployer's own data and a human in the loop.
- **Environmental cost:** Training 7B-scale models consumes substantial energy; reusing the open weights (rather than retraining) and using quantized inference reduces downstream footprint.
- **Openness trade-off:** Apache 2.0 licensing maximizes access and auditability of the weights, but also means misuse cannot be revoked — a deliberate trade-off users should weigh.

## Evaluation Data

Reported by Mistral AI (base v0.1 unless noted) and independently reproduced by the community:

| Benchmark | Metric | Mistral 7B | Comparison |
|---|---|---|---|
| MMLU (5-shot) | accuracy | 60.1% | Llama 2 13B: 55.0% |
| HellaSwag (0-shot) | accuracy | 81.3% | Llama 2 13B: 80.7% |
| ARC-Challenge (0-shot) | accuracy | 55.5% | Llama 2 13B: 55.4% |
| GSM8K (8-shot, maj@8) | accuracy | 52.2% | Llama 2 13B: 34.3% |
| HumanEval (0-shot) | pass@1 | 30.5% | Llama 2 13B: 18.9% |
| MT-Bench (Instruct v0.2) | score /10 | 7.6 | Llama 2 13B Chat: 6.65 |

Key claim from the paper: Mistral 7B outperforms Llama 2 13B on all evaluated benchmarks despite having roughly half the parameters. Note that benchmark contamination cannot be ruled out given the undisclosed training data.

## Citation

```bibtex
@misc{jiang2023mistral7b,
  title={Mistral 7B},
  author={Albert Q. Jiang and Alexandre Sablayrolles and Arthur Mensch and others},
  year={2023},
  eprint={2310.06825},
  archivePrefix={arXiv}
}
```

---

*This model card was prepared from public sources: the Mistral 7B paper (arXiv:2310.06825), Mistral AI's release announcements and documentation, and the Hugging Face model card for `mistralai/Mistral-7B-Instruct-v0.2`. It follows the model card framework of Mitchell et al. (2019).*
