<p align="center">
  <img src="assets/header.svg" width="100%" alt="Mahrane Amor: AI Engineer and MLOps, final-year student, Monastir, Tunisia">
</p>

<p align="center">
  <b>I take machine-learning models from the notebook to production:</b><br>
  versioned data, tracked experiments, honest evaluation, containerised serving, monitoring and retraining.
</p>

<p align="center">
  <a href="https://mahranamor.github.io"><img src="https://img.shields.io/badge/Portfolio-mahranamor.github.io-2563eb?style=for-the-badge" alt="Portfolio"></a>
  <img src="https://img.shields.io/badge/Focus-AI%20Engineering%20%C2%B7%20MLOps-7c3aed?style=for-the-badge" alt="Focus: AI Engineering and MLOps">
  <img src="https://img.shields.io/badge/Open%20to-PFE%20%2F%20internship%20%2F%20junior%20roles-16a34a?style=for-the-badge" alt="Open to opportunities">
</p>

---

## 🔁 How I ship ML systems

```mermaid
flowchart LR
    A["📦 Data<br/>DVC · validation"] --> B["🧪 Train<br/>MLflow tracking"]
    B --> C["📏 Evaluate<br/>sealed tests · baselines"]
    C --> D["🏷️ Register<br/>champion / challenger"]
    D --> E["🚀 Serve<br/>FastAPI · Docker · K8s"]
    E --> F["📈 Monitor<br/>Prometheus · Evidently"]
    F -- "drift > threshold" --> B
```

| Stage | What I do | Where you can see it |
|---|---|---|
| **Data** | Version datasets and artefacts with DVC; block the pipeline on invalid batches | [Fraud detection MLOps](https://github.com/MahranAmor/MLOPS-Fraud-Detection) |
| **Training** | Track every run in MLflow (params, metrics, Git and DVC tags); compare several model families | [Fraud detection MLOps](https://github.com/MahranAmor/MLOPS-Fraud-Detection), [TalentMatch AI](https://github.com/MahranAmor/Ai-Talent-Match) |
| **Evaluation** | Sealed test sets opened once, baselines, confidence intervals, cross-dataset tests; I report missed targets | [TalentMatch AI](https://github.com/MahranAmor/Ai-Talent-Match), [Fall detection](https://github.com/MahranAmor/UR-Fall-Detection) |
| **Release** | MLflow registry with a `champion` alias; a challenger is promoted only if it wins **and** passes a scenario test | [Fraud detection MLOps](https://github.com/MahranAmor/MLOPS-Fraud-Detection) |
| **Serving** | FastAPI services, Docker images with immutable tags, Kubernetes deployments with automatic rollback | [Fraud detection MLOps](https://github.com/MahranAmor/MLOPS-Fraud-Detection), [TalentMatch AI](https://github.com/MahranAmor/Ai-Talent-Match) |
| **Operations** | Prometheus metrics and alerts, Evidently drift reports, drift-triggered retraining from Jenkins | [Fraud detection MLOps](https://github.com/MahranAmor/MLOPS-Fraud-Detection) |

---

## 🏆 Flagship: [Fraud detection, end-to-end MLOps platform](https://github.com/MahranAmor/MLOPS-Fraud-Detection)

A card-fraud detector run as a full MLOps loop: data and models are versioned, a drift report decides
when to retrain, a new model reaches production only after beating the current one, and production is
monitored.

```mermaid
flowchart TB
    subgraph CT ["① Continuous training: Jenkins"]
        direction LR
        V[Data validation] --> DR{"Drift > 30 %?<br/>(Evidently)"}
        DR -- yes --> T["Train 4 models<br/>RF · XGBoost · LightGBM · CatBoost"]
        T --> CC{"Challenger beats<br/>champion (PR-AUC)?"}
        CC -- yes --> ST["Scenario test<br/>≥ 9 / 11 real frauds"]
    end
    subgraph CD ["② Delivery and operations"]
        direction LR
        R[("MLflow registry<br/>alias champion")] --> D["Deploy pipeline<br/>Docker tag build-commit<br/>kubectl + auto rollback"]
        D --> K["Kubernetes<br/>FastAPI /predict · Next.js"]
        K -- /metrics --> P[Prometheus] --> AM["Alertmanager → Slack"]
    end
    CT -- "promoted champion" --> CD
```

- **Two Jenkins pipelines:** continuous training (validation → drift → training → promotion) and deployment (pull the champion from the registry, build, roll out, roll back on failure).
- **Quality gates:** blocking data validation, PR-AUC champion / challenger rule, a recall gate on 11 real frauds, and 23 unit tests.
- **Observability:** prediction latency histogram, drift metrics pushed to the API, CI results through the Pushgateway, Slack alerts.

`DVC` `DagsHub` `MLflow` `Jenkins` `Docker` `Kubernetes` `Helm` `Prometheus` `Alertmanager` `Evidently` `FastAPI` `Next.js` `LightGBM`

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

#### [Bitcoin GML: illicit transactions](https://github.com/ademghorbel/bitcoin-gml)
Graph ML on the Elliptic dataset (203k transactions) with a **temporal split**, to avoid leaking the future.
- Centralities, node2vec, GCN / GraphSAGE / GAT (5 seeds), hybrid GNN embeddings + RF.
- Best illicit F1 **0.830**; overfitting check and drift tests.

`PyTorch Geometric` `NetworkX` `Kaggle GPU`<br>
<sub>with Mohamed Adam Ghorbel</sub>

</td>
<td width="50%" valign="top">

#### [GlioScan: 3D brain tumor segmentation](https://github.com/MahranAmor/-3D-brain-tumor-segmentation)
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
| [Road accident severity prediction](https://github.com/MahranAmor/road-accident-severity-prediction) | ML on French road accident data (2022), served by a FastAPI backend |
| [Tayara.tn vehicle scraper](https://github.com/MahranAmor/Tayara.tn-Vehicle--Scraper) | n8n workflow and Python script that turn vehicle ads into a clean CSV, with a Mistral agent |

</details>
