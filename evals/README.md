# Creative Guild Behavioral Evals (`Inspect AI`)

Uses [Inspect AI](https://inspect.aisi.org.uk/) + the portable `evals/evals.json` manifest to measure protocol compliance, anti-bandwagon lexical diversity, blind rubric quality, and LLM call/latency economics across Guild presets.

## Running Locally at \$0 (e.g., `llama-server` / `gemma-4-12b-it`)

Note: Pass `-M responses_api=false` so Inspect AI's OpenAI-compatible provider uses `/v1/chat/completions` and forwards `chat_template_kwargs` (`enable_thinking: false`) cleanly to `llama-server`.

```bash
OPENAI_BASE_URL=http://127.0.0.1:8089/v1 OPENAI_API_KEY=local \
  .venv/bin/inspect eval evals/guild_size_eval.py \
  --model openai/unsloth/gemma-4-12b-it-GGUF:UD-Q4_K_XL \
  -M responses_api=false \
  --max-connections 2 \
  --max-samples 2 \
  --log-dir logs/guild_size_exp
```

Inspect transcripts and traces locally:
```bash
.venv/bin/inspect view --log-dir logs/guild_size_exp
```

## Baseline Findings (2026-12-19, `gemma-4-12b-it`, 8 samples, \$0.00)
- **Standard (`6×3`)** was the clear quality/cost sweet spot across both `naming_sprint` (8.2/10, 24 calls) and `arch_standard` (8.2/10, 26 calls, cleanest modular architecture).
- **Sprint (`4×2`)** regressed on `naming_sprint` (4.2/10 vs. 6.2/10 baseline) because dropping Round 2 cross-domain grounding let 4 experts amplify literary jargon during peer raiding.
- **Full Salon (`8×3`)** showed diminishing returns on text-only tasks (+23–42% more calls than `6×3` for identical 8.2/10 scores), confirming `8×3` should be reserved for flagship **multimodal/visual** work with an independent Explainer.
- **Scorer takeaway:** Single-sample 1–10 rubric scoring saturated at `8.2/10` across all 4 `arch_standard` conditions; add swapped-order blind pairwise judging for high-resolution A/B discrimination.

## Model-Tier Mixing Guidance (Keeping Evals Sharp & Near-\$0)

You do **not** need to run the entire multi-agent Guild on an expensive frontier model just to catch regressions:

| Role | Recommended Model Tier | Cost | Why |
| :--- | :--- | :---: | :--- |
| **Daily Protocol Canary** *(Sprint/Standard generation)* | Local 12B–32B (`gemma-4-12b-it`) | **\$0** | Stricter stress-test for prompt clarity, format compliance, QC retries, and anti-cliché discipline. |
| **Blind Pairwise / Rubric Judge** *(scoring winners)* | Frontier model (e.g., Gemini Pro / Flash) | **< \$0.01** *(2–4 calls)* | Eliminates small-model rubric saturation (e.g., 12B scoring all 4 architectures `8.2/10`) and catches subtle craft/originality gaps. |
| **Release-Gate Full Salon A/B** *(major `SKILL.md` upgrades)* | Frontier model end-to-end | **~\$1–\$3** *(rare)* | Validates multimodal/visual craft and 8-way persona separation before shipping major changes. |
