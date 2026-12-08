<p align="center">
  <img src="assets/header.svg" width="100%" alt="Mahrane Amor: AI Engineering student, Monastir, Tunisia">
</p>

<p align="center"><i>NLP · computer vision · graph ML · MLOps: models that are measured honestly and shipped as working apps</i></p>

<p align="center">
  <a href="https://mahranamor.github.io"><img src="https://img.shields.io/badge/Portfolio-mahranamor.github.io-2563eb?style=for-the-badge" alt="Portfolio"></a>
</p>

---

### About me

- I build end-to-end AI systems: data, models, evaluation, API and user interface.
- I care about **evaluation**: sealed test sets scored once, baselines, confidence intervals, and
  reports that say when a target is missed.
- I work on modest hardware (one RTX 4050, 6 GB) and on Kaggle GPUs, with open, local models.

---

### ⭐ Featured projects

<table>
<tr>
<td width="50%" valign="top">

#### [TalentMatch AI](https://github.com/MahranAmor/Ai-Talent-Match)
Local multi-agent recruitment assistant for the Tunisian and French job markets.
- **Candidate side:** CV → ESCO-coded profile → search in 600 real offers → fit score with skill gaps →
  application where every sentence is checked against the CV (NLI).
- **Recruiter side:** inclusive job offers, explained ranking, counterfactual bias audit.
- Fresh sealed test: offer search NDCG@10 **+11 %**; unsupported sentences in applications
  34 % → **8.5 %**.

`FastAPI` `React` `LightGBM` `Qwen 2.5` `mDeBERTa` `BGE-M3` `ESCO` `SQLite`<br>
<sub>with Mohamed Adam Ghorbel</sub>

</td>
<td width="50%" valign="top">

#### [Fall detection from video](https://github.com/MahranAmor/UR-Fall-Detection)
Fall / no-fall from a video, with a demo for a video file, a folder or a live camera.

<img src="https://raw.githubusercontent.com/MahranAmor/UR-Fall-Detection/main/docs/demo_fall.gif" width="100%" alt="Fall detection demo">

- Hand-made descriptors (HOG, LBP, SIFT + KNN / SVM / RF) compared with CNNs and skeleton models
  (rules, LSTM, graph network).
- Tested on **3 more datasets** (new cameras, rooms and people).
- **Skeleton LSTM** chosen: **0.82 to 0.90** of the videos right on datasets it never saw, while image
  models fall to chance level there.

`PyTorch` `MediaPipe` `YOLOv8` `OpenCV` `scikit-learn`

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [Bitcoin GML: illicit transaction detection](https://github.com/ademghorbel/bitcoin-gml)
Graph machine learning on the Elliptic dataset (203k Bitcoin transactions, 49 time steps), with a
temporal split (train on steps 1–34, test on 35–49).
- Centralities, DeepWalk / node2vec, GCN, GraphSAGE and GAT (5 seeds), and hybrid GNN embeddings + RF.
- Best illicit F1: **0.830** (Random Forest); GraphSAGE embeddings + RF 0.818.
- Overfitting check, drift tests and an interactive graph explorer.

`PyTorch Geometric` `NetworkX` `gensim` `scikit-learn` `Kaggle GPU`<br>
<sub>with Mohamed Adam Ghorbel</sub>

</td>
<td width="50%" valign="top">

#### [Fraud detection: MLOps platform](https://github.com/MahranAmor/MLOPS-Fraud-Detection)
End-to-end platform for detecting fraudulent card transactions.
- Data versioned with DVC, experiments and model registry in MLflow.
- Retraining triggered by data drift (Evidently); champion / challenger promotion with a scenario test.
- Deployment on Kubernetes with automatic rollback; monitoring with Prometheus.

`FastAPI` `Next.js` `DVC` `MLflow` `Jenkins` `Docker` `Kubernetes` `Prometheus` `Evidently`

</td>
</tr>
</table>

---

### More projects

| Project | What it does |
|---|---|
| [GlioScan: 3D brain tumor segmentation](https://github.com/MahranAmor/-3D-brain-tumor-segmentation) | 2D and 3D U-Net on BraTS 2021 MRI with a FastAPI web UI; mean Dice **0.942** |
| [Road accident severity prediction](https://github.com/MahranAmor/road-accident-severity-prediction) | ML on French road accident data (2022), served by a FastAPI backend |
| [Anomaly detection in 5G networks](https://github.com/MahranAmor/Intelligent-Monitoring-and-Anomaly-Detection-in-5G-Networks) | Anomaly detection on 5G network metrics, with a real-time pipeline (Kafka streaming, FastAPI) |
| [Tayara.tn vehicle scraper](https://github.com/MahranAmor/Tayara.tn-Vehicle--Scraper) | n8n workflow and Python script that turn vehicle ads into a clean CSV, with a Mistral agent |

---

### 🛠️ Tech stack

**Languages:** Python · SQL · TypeScript · JavaScript<br>
**ML / DL:** PyTorch · PyTorch Geometric · scikit-learn · LightGBM · Hugging Face Transformers · OpenCV · MediaPipe · YOLO<br>
**NLP / LLM:** RAG · NLI verification · sentence embeddings (BGE-M3, e5) · local LLMs (Qwen, Llama) · LangGraph<br>
**MLOps / back end:** FastAPI · Docker · Kubernetes · DVC · MLflow · Jenkins · Prometheus · Evidently · SQLite<br>
**Front end:** React · Next.js · Tailwind CSS<br>
**Tools:** Git · Jupyter · Kaggle · n8n
