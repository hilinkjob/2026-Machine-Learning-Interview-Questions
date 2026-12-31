# Daily Machine Learning Interview Questions by Linkjob.ai

**This interview-question repository tracks recently reported Machine Learning and AI interview questions at major North American tech companies.**

✔️ While this repository includes only a fraction of available interview questions, we invite you to explore the comprehensive guides at [https://www.linkjob.ai/interview-questions/](https://www.linkjob.ai/interview-questions/). **Linkjob AI is an AI interview assistant that helps you get through interviews more smoothly.**

---

<div align="center">
<p>
    <a href="https://www.linkjob.ai/?utm_source=github&utm_medium=repo&utm_campaign=ml">
        <img src="./static/img/linkjob-cta.svg" alt="Try Linkjob.ai — Real-Time AI Interview Assistant">
    </a>
</p>

---
<h4>
Only interview questions added in the last 7 days are listed due to capacity constraints.
<br>
For a complete list, click the following link below:
</h4>
<a href="https://www.linkjob.ai/interview-questions/?utm_source=github&utm_medium=full_list&utm_campaign=ml">
    <img src="./static/img/full-guides-cta.svg" alt="Complete list of interview guides on Linkjob.ai">
</a>
</div>

---
## Daily Interview Question List  🌐 🧭 🏆

Each row lists the company, role/track, interview round, a concise summary of the question, a related Linkjob AI guide when one exists, and a link to real-time AI interview assistance.

<!-- TABLE_START -->
<p align="center"><sub>Last updated: <b>Dec 30, 2026</b> · 9 questions shown from the last 7 days · 23 stored</sub></p>

| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |
| --- | --- | --- | --- | --- | --- | --- |
| **OuterSignal** | Machine Learning Engineer | Technical Screen | Round 1 screen for an engineering-heavy MLE role: besides SFT, have you worked on RLVR / GRPO, and what interesting reward hacking did you run into during post-training; walk through your most insightful retrieval / ranking project; which recommender architecture do you prefer or commonly use (e.g., two-tower), and what is the ratio of deep learning to traditional ML on your team; describe your stack - which databases you use, which continuous training and evaluation services and pipelines you built or needed to understand, your training and inference infra, GPUs and cloud provider, and whether you do inference engineering yourselves or have a dedicated team. | [📖 Guide](https://www.linkjob.ai/interview-questions/google-machine-learning-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 30 |
| **LinkedIn** | Senior Machine Learning Engineer (Software Engineer - AI) | Onsite | Five one-hour onsite rounds: (1) AI coding: a harder version of LeetCode 1478 - partition one-dimensional points to minimize the mean squared (L2) distance, which needs DP plus prefix sums and prefix sums of squares, and prove to the interviewer why L2 distance requires the mean rather than the median; follow-up: a simpler approach if the solution does not have to be optimal (k-means clustering); (2) an easy-to-medium coding question; (3) recommendation system design covering retrieval, ranking, features, samples, and offline/online metrics; (4) behavioral / manager round with resume project questions; (5) AI fundamentals on decision trees and neural networks. The phone screen was LeetCode 21 (merge two sorted lists) plus ML fundamentals such as overfitting/underfitting, dropout, and regularization. | [📖 Guide](https://www.linkjob.ai/interview-questions/linkedin-software-engineer-interview-questions/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 30 |
| **Roblox** | Applied Scientist Intern | Technical Screen (Data Analysis + Modeling) | After an HR screen that focused on how well your research direction matches the company, the first technical round was hands-on data work in Python: (1) given a CSV file, use pandas to filter by date, group by, and compute statistics such as averages; (2) a regression modeling task similar to Kaggle house-price prediction, with free choice of model - process the data, train a model, and output predictions in the required format for submission. | [📖 Guide](https://www.linkjob.ai/interview-questions/roblox-software-engineer-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 30 |
| **OpenAI** | Software Engineer (ML Coding) | Phone Screen (ML Coding) | 60-minute ML coding screen: you get starter code for a small transformer with four planted bugs (e.g., the attention output wrongly returns v, the attention mask does not add -inf, the position embedding is never initialized, plus a bug around the loss); debug it, then implement KV cache decoding by hooking a provided KV cache interface into the model. | [📖 Guide](https://www.linkjob.ai/interview-questions/openai-ml-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 29 |
| **CoreWeave** | Software Engineer (Inference) | Technical Interview (ML Inference, No Coding) | One-hour inference-team interview: after upgrading production to a new vLLM version, customers report worse performance the next day - which metrics do you check, and how do you reproduce and compare? Follow-ups: TTFT is unchanged but whole requests take longer, traffic, token counts and KV cache metrics (utilization, prefix cache hit rate, evictions) are unchanged - what next; how would you benchmark and profile the old and new engines side by side and read the PyTorch Profiler GPU traces when individual kernel timings look the same? Prep topics included GPU kernel compute- vs. memory-bound optimization, Tensor Core matmul estimates, FP8 vs. BF16 attention, validating FP8 quantization of a 70B model, million-token attention, and softmax stability. | [📖 Guide](https://www.linkjob.ai/interview-questions/nvidia-deep-learning-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 29 |
| **LinkedIn** | Staff Machine Learning Engineer | Onsite (Coding, ML Foundations, AI Coding, ML System Design) | Five-round staff MLE onsite: (1) implement an AlertManager that records alerts of different severities, queries alerts from the last 15 minutes, counts the severity distribution for the current calendar hour, and aggregates the last 15 minutes by minute to find, for each minute, the first later minute with a higher alert volume; (2) logistic regression deep dive (assumptions, MLE, loss and gradient derivation, cross-entropy vs. MSE, behavior on linearly separable data) plus overfitting from high-dimensional sparse feature crosses and what to check, in priority order, when offline metrics improve but the online A/B test does not; (3) with an AI coding agent allowed, benchmark and optimize inference of a character-level language model without changing its output, then apply INT8 quantization to the embedding and evaluate the quality loss; and (4) design a LinkedIn Ads Qualified Lead Optimization system that uses downstream conversion signals from advertisers' CRMs (multi-stage conversion funnel, multi-task learning, delayed feedback, label construction, auction ranking). | [📖 Guide](https://www.linkjob.ai/interview-questions/linkedin-software-engineer-interview-questions/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 28 |
| **Pinterest** | Machine Learning Engineer | Technical Screen (Coding / ML Fundamentals) | One-hour phone screen: (1) given a dictionary mapping group ids to elements (an element can appear in several groups), write a class that tells whether two elements are connected directly or through chains of shared groups; and (2) ML basics: explain bias vs. variance, whether vanishing gradients are more likely in shallow or later layers, and what logistic regression is. | [📖 Guide](https://www.linkjob.ai/interview-questions/pinterest-codesignal-prep-experience-strategies-2025/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 27 |
| **Uber** | Machine Learning Engineer | Virtual Onsite (Coding / Algorithms / ML System Design) | Virtual onsite loop: (1) count distinct travelers for each consecutive 3-city destination triplet from an unordered trip log (with follow-up when the log exceeds memory using sharding/MapReduce); (2) implement a random 3x9 bingo card generator with 5 numbers per row, at least one non-zero cell per column, and column-specific number ranges; and (3) design an ML system to predict ride-hailing trip duration from offline trip history and noisy real-time GPS updates every 3 seconds. | [📖 Guide](https://www.linkjob.ai/interview-questions/uber-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 26 |
| **Apple** | Machine Learning Engineer | Onsite (System Design / Coding / Agentic AI) | Agentic AI virtual onsite: (1) design an agentic AI system to process a real-time data stream; (2) implement an LRU cache (with Python OrderedDict, LFU follow-up, and CAP theorem discussion); and (3) answer agentic design questions (when to use multi-agent systems, RAG vs. regex, long-context handling, context assembly) followed by designing ChatGPT. | [📖 Guide](https://www.linkjob.ai/interview-questions/apple-machine-learning-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=ml) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml) | Dec 25 |
<!-- TABLE_END -->

## ⚠️ Disclaimer

Questions are paraphrased summaries of publicly shared candidate interview experiences and are provided for interview preparation only. Company names and trademarks belong to their respective owners; this repository is not affiliated with or endorsed by any of the companies listed.

---

<p align="center">
  Built with ❤️ by <a href="https://www.linkjob.ai/?utm_source=github&utm_medium=footer&utm_campaign=ml"><b>Linkjob.ai</b></a> — an AI interview assistant that helps you get through interviews more smoothly.
</p>
