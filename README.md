<p align="center">
  <img src="assets/header.svg" width="100%" alt="Mahrane Amor: AI Engineer and MLOps, final-year student, Monastir, Tunisia">
</p>

<p align="center">
  <b>I take machine-learning models from the notebook to production:</b><br>
  versioned data, tracked experiments, honest evaluation, containerised serving, monitoring and retraining.
</p>

<p align="center">
  <a href="https://mahranamor.github.io"><img src="https://img.shields.io/badge/Portfolio-mahranamor.github.io-2563eb?style=for-the-badge" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/mahran-amor-77a424224"><img src="https://img.shields.io/badge/LinkedIn-Mahrane%20Amor-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <img src="https://img.shields.io/badge/Focus-AI%20Engineering%20%C2%B7%20MLOps-7c3aed?style=for-the-badge" alt="Focus: AI Engineering and MLOps">
  <img src="https://img.shields.io/badge/Open%20to-PFE%20%2F%20internship%20%2F%20junior%20roles-16a34a?style=for-the-badge" alt="Open to opportunities">
</p>

---

## 🏆 Flagship MLOps project

<table>
<tr>
<td valign="top">

#### [Fraud detection: end-to-end MLOps platform](https://github.com/MahranAmor/MLOPS-Fraud-Detection)
Card-fraud detection run as a full loop: **DVC** data versioning → **MLflow** tracking and registry →
**drift-triggered retraining** in Jenkins (Evidently) → champion / challenger promotion with a scenario
test → **Docker + Kubernetes** deployment with automatic rollback → **Prometheus** monitoring and Slack alerts.

`DVC` `MLflow` `Jenkins` `Docker` `Kubernetes` `Prometheus` `Evidently` `FastAPI` `Next.js` `LightGBM`

➡️ <a href="https://github.com/MahranAmor/MLOPS-Fraud-Detection#-at-a-glance-english">Architecture, pipelines and quality gates</a>

</td>
</tr>
</table>

---

## 🤖 AI engineering projects

<table>
<tr>
<td width="50%" valign="top">

#### [TalentMatch AI](https://github.com/MahranAmor/Ai-Talent-Match)
Multi-agent recruitment assistant running **100 % locally** (one 6 GB GPU, no cloud API).
- 7 agents: CV profiling (ESCO), hybrid search (BM25 + dense, RRF), LightGBM ranking, RAG letter
  writing with an **NLI fact-checker**, inclusive offer writing, explained ranking, bias audit.
- Engineered as a product: FastAPI + background job queue, React UI, accounts and roles, SQLite,
  personal-data retention, **180 automated tests**.
- Each agent benchmarked, then scored once on a sealed test: offer search NDCG@10 **+11 %**;
  unsupported sentences 34 % → **8.5 %**.

`Qwen 2.5` `mDeBERTa` `BGE-M3` `LightGBM` `FastAPI` `React` `SQLite`<br>
<sub>with Mohamed Adam Ghorbel</sub>

</td>
<td width="50%" valign="top">

#### [Fall detection from video](https://github.com/MahranAmor/UR-Fall-Detection)

<img src="https://raw.githubusercontent.com/MahranAmor/UR-Fall-Detection/main/docs/demo_fall.gif" width="100%" alt="Fall detection demo">

- Traditional vs deep methods: HOG / LBP / SIFT + KNN, SVM, RF; CNNs; skeleton rules, LSTM, graph network.
- Chosen for **generalisation**: tested on 3 extra datasets, the skeleton LSTM gets **0.82–0.90**
  of unseen videos right, while image models drop to chance.
- Real-time demo for a video, a folder or a live camera.

`PyTorch` `MediaPipe` `YOLOv8` `OpenCV`

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [Bitcoin GML: illicit transactions](https://github.com/MahranAmor/bitcoin-gml)
Graph ML on the Elliptic dataset (203k transactions) with a **temporal split**, to avoid leaking the future.
- Centralities, node2vec, GCN / GraphSAGE / GAT (5 seeds), hybrid GNN embeddings + RF.
- Best illicit F1 **0.830**; overfitting check and drift tests.

`PyTorch Geometric` `NetworkX` `Kaggle GPU`<br>
<sub>with Mohamed Adam Ghorbel</sub>

</td>
<td width="50%" valign="top">

#### [GlioScan: 3D brain tumor segmentation](https://github.com/MahranAmor/GlioScan)
2D and 3D U-Net on BraTS 2021 MRI, served through a FastAPI web UI.
- Mean Dice **0.942** (WT 0.926 · TC 0.953 · ET 0.946).
- Trained on a single 6 GB laptop GPU (about 80 min for the 3D model).

`PyTorch` `U-Net` `FastAPI` `NIfTI`

</td>
</tr>
</table>

---

## ✅ Engineering practices

- **Reproducible:** data and models versioned with DVC, every MLflow run tagged with its Git commit and data version.
- **Measured honestly:** test sets sealed until the end and scored once; baselines and confidence intervals; failures documented, not hidden.
- **Tested:** unit tests on APIs and pipeline rules, plus quality gates on real data before any promotion.
- **Safe by default:** secrets only in environment variables, personal data kept out of Git, local models when data is sensitive.
- **Documented:** architecture diagrams, run guides and reports with every project.

---

## 🧰 Toolbox

**MLOps & infrastructure**<br>
<img src="https://img.shields.io/badge/DVC-13ADC7?style=flat-square&logo=dvc&logoColor=white" alt="DVC">
<img src="https://img.shields.io/badge/MLflow-0194E2?style=flat-square&logo=mlflow&logoColor=white" alt="MLflow">
<img src="https://img.shields.io/badge/Jenkins-D24939?style=flat-square&logo=jenkins&logoColor=white" alt="Jenkins">
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
<img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes">
<img src="https://img.shields.io/badge/Helm-0F1689?style=flat-square&logo=helm&logoColor=white" alt="Helm">
<img src="https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white" alt="Prometheus">
<img src="https://img.shields.io/badge/Evidently-FF6F61?style=flat-square" alt="Evidently">
<img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git">

**Serving & apps**<br>
<img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
<img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React">
<img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js">
<img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
<img src="https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white" alt="n8n">

**Machine learning**<br>
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch">
<img src="https://img.shields.io/badge/PyG-3C2179?style=flat-square&logo=pyg&logoColor=white" alt="PyTorch Geometric">
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn">
<img src="https://img.shields.io/badge/LightGBM-2E7D32?style=flat-square" alt="LightGBM">
<img src="https://img.shields.io/badge/XGBoost-1A73E8?style=flat-square" alt="XGBoost">
<img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV">

**LLM & NLP**<br>
<img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face">
<img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama">
<img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph">
<img src="https://img.shields.io/badge/RAG-6d28d9?style=flat-square" alt="RAG">
<img src="https://img.shields.io/badge/NLI%20verification-0f766e?style=flat-square" alt="NLI verification">

---

<details>
<summary><b>More projects</b></summary>

| Project | What it does |
|---|---|
| [Anomaly detection in 5G networks](https://github.com/MahranAmor/Intelligent-Monitoring-and-Anomaly-Detection-in-5G-Networks) | Anomaly detection on 5G network metrics, with a real-time pipeline (Kafka streaming, FastAPI) |
| [Road accident severity prediction](https://github.com/MahranAmor/road-accident-severity-prediction) | XGBoost on 55k French accidents (2022), tuned for recall: 82 % of severe accidents caught vs 45 % for the plain model; FastAPI backend |
| [Tayara.tn vehicle scraper](https://github.com/MahranAmor/Tayara.tn-Vehicle--Scraper) | n8n workflow and Python script that turn vehicle ads into a clean table, with a Mistral agent |

</details>
