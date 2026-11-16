# 🫁 ChestX-AI — Deep Learning Chest Radiograph Diagnostic Platform

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![TorchXRayVision](https://img.shields.io/badge/TorchXRayVision-ResNet50-blueviolet?style=for-the-badge)](https://github.com/mlmed/torchxrayvision)
[![OpenCV](https://img.shields.io/badge/OpenCV-CLAHE%20Enhance-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

A clinical-grade artificial intelligence web application for automated chest radiograph classification across 18 cardiopulmonary pathologies, equipped with CLAHE contrast enhancement, Grad-CAM visual explanations, anatomical segmentation, and printable PDF diagnostic reports.

</div>

---

## 📌 Clinical Overview

Chest radiography is the most frequently requested diagnostic imaging procedure globally. **ChestX-AI** assists medical professionals by processing standard posteroanterior (PA) / anteroposterior (AP) chest X-rays. Using deep residual networks pre-trained on large-scale radiological datasets (NIH ChestX-ray14, CheXpert, PadChest), the system outputs probability distributions for **18 distinct thoracic conditions**, highlights localized findings via **Grad-CAM**, and packages the diagnosis into an exportable medical report.

---

## 🌟 Key Features

- **🔬 Multi-Label Pathological Classification**: Identifies **18 pathologies** simultaneously, calculating calibrated clinical likelihood scores.
- **🖼️ CLAHE Contrast Enhancement**: Applies *Contrast Limited Adaptive Histogram Equalization* to reveal subtle lung parenchymal opacities and pleural abnormalities.
- **💡 Explainable AI (XAI)**: Generates high-resolution **Grad-CAM heatmaps** overlaid directly on original radiographs to pinpoint radiological evidence.
- **🫁 Anatomical Segmentation**: Segmental boundary visualization of the thoracic cavity, lung fields, and cardiac silhouette.
- **📄 Clinical PDF Report Generation**: One-click generation of professional medical reports containing patient metadata, original vs. equalized X-rays, pathology breakdown, heatmaps, and doctor sign-off fields.

---

## 🩺 Clinical Pathologies Detected

| Category | Conditions Detected |
|:---|:---|
| **Infections & Infiltrates** | Pneumonia, Infiltration, Consolidation, Lung Abscess |
| **Pleural Diseases** | Pleural Effusion, Pneumothorax, Pleural Thickening |
| **Cardiovascular & Structural** | Cardiomegaly, Aortic Enlargement, Hernia |
| **Nodular & Masses** | Mass, Nodule |
| **Chronic & Fibrotic** | Emphysema, Fibrosis, Atelectasis, Edema |

---

## 🛠️ Installation & Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Manjunathdesai18/CHEST-X-RAY.git
cd CHEST-X-RAY
```

### 2. Set Up Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```
Open your browser and navigate to: `http://localhost:5000`

---

## 👨‍💻 Author

**Manjunath Desai**
- GitHub: [@Manjunathdesai18](https://github.com/Manjunathdesai18)
- Email: manjunathdesai920@gmail.com

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).
