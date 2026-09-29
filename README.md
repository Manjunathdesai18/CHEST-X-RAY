<div align="center">
  <h1>🫁 Chest X-Ray Diagnostics AI Web App</h1>
  <p><i>A powerful, Deep Learning-based web application for analyzing chest X-rays, providing disease classification, anatomical segmentation, and explainable AI heatmaps.</i></p>
  <!-- Badges -->
  <p>
    <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white" alt="Python 3.11" />
    <img src="https://img.shields.io/badge/Flask-Web_Framework-green?logo=flask&logoColor=white" alt="Flask" />
    <img src="https://img.shields.io/badge/PyTorch-Deep_Learning-red?logo=pytorch&logoColor=white" alt="PyTorch" />
    <img src="https://img.shields.io/badge/OpenCV-Image_Processing-yellow?logo=opencv&logoColor=white" alt="OpenCV" />
    <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License" />
  </p>
</div>
---
## 🌟 Key Features
*   **🧬 Advanced Pathological Detection**: Powered by **ResNet50** (via `TorchXRayVision`), detecting up to **18 different chest pathologies** (e.g., Pneumonia, Cardiomegaly, Effusion, Mass).
*   **🖼️ Intelligent Preprocessing**: Automatic **CLAHE** (Contrast Limited Adaptive Histogram Equalization) enhancement to improve X-Ray image clarity before model analysis.
*   **💡 Explainable AI (XAI)**: Generates highly detailed **Grad-CAM heatmaps** to visualize the specific regions of the lungs driving the AI's diagnosis, ensuring trust and transparency.
*   **🫁 Anatomical Segmentation**: Precise semantic segmentation masking of the lungs and heart.
*   **📄 Premium PDF Reporting**: Generate, preview, and download professional PDF reports containing patient details, original vs. processed images, heatmaps, and full diagnostic findings.
*   **📈 Performance Dashboard**: Dedicated Evaluation page showcasing Model Accuracy, AUC Scores, and Confusion Matrix benchmarks.
*   **🔐 Secure Authentication**: Integrated user registration and login system.
*   **✨ Modern & Responsive UI**: Stunning Glassmorphism design with Dark Mode support, ensuring a premium user experience across all devices.
## 🛠️ Technologies Built With
### Backend & AI
*   **Python 3.11**
*   **Flask** (Web Framework & Routing)
*   **PyTorch & TorchXRayVision** (Deep Learning & Inference)
*   **OpenCV, NumPy, Pillow** (Image Processing & Manipulation)
*   **FPDF** (Automated PDF Report Generation)
*   **SQLite & Flask-SQLAlchemy** (Database & User Management)
### Frontend
*   **HTML5 & CSS3** (Custom Variables, Glassmorphism aesthetics)
*   **Vanilla JavaScript** (Dynamic interactions)
---
## 🚀 Getting Started
Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.
### Prerequisites
Ensure you have the following installed:
*   **Python 3.11** (Strictly recommended for dependency compatibility)
*   *Optional but recommended: A virtual environment (like `venv` or `conda`)*
### Installation
1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/CHEST-X-RAY.git
    git clone https://github.com/Manjunathdesai18/CHEST-X-RAY.git
    cd CHEST-X-RAY
    ```
2.  **Create a Virtual Environment (Recommended):**
    ```bash
    python -m venv venv
    
    # On Windows:
    venv\Scripts\activate
    # On macOS/Linux:
    source venv/bin/activate
    ```
3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    > **Note:** Ensure you have the correct version of PyTorch installed for your hardware (CPU or CUDA). Check [PyTorch's official site](https://pytorch.org/get-started/locally/) for specific installation commands if needed.
### Running the Application
1.  **Initialize and Run:**
    ```bash
    python app.py
    ```
2.  **Access the Dashboard:**
    Open your favorite web browser and navigate to:
    👉 `http://127.0.0.1:5000`
---
## 📖 Step-by-Step Usage Guide
1.  **Register / Login**: Create a secure account and log in to access the diagnostic tools.
2.  **Upload X-Ray**: Navigate to the **Detect** page and upload a standard Chest X-Ray image (PNG, JPG, JPEG).
3.  **AI Processing**: The system will automatically run CLAHE enhancement and pass the image through the ResNet50 model.
4.  **Review Results**:
    *   **Predictions**: View the calculated probabilities for various diseases.
    *   **Visualizations**: Analyze the Segmentation masks and Grad-CAM Heatmaps side-by-side to understand the AI's focus areas.
5.  **Generate Report**: Click the **Download Report** button to get a comprehensive, ready-to-print PDF report for medical records.
6.  **Evaluate Model**: Check the **Evaluation** tab to review the underlying model's benchmark performance metrics.
---
## 📸 Screenshots
*(Add screenshots of your application here once uploaded to GitHub)*
<details>
  <img width="1918" height="875" alt="Screenshot 2025-12-15 135132" src="https://github.com/user-attachments/assets/81a4c66e-55ec-4c98-a9ee-0d9ec5e919d5" />

<summary>Click to expand screenshots</summary>
|
 Login/Register Page 
 <img width="1915" height="867" alt="Screenshot 2025-12-15 135516" src="https://github.com/user-attachments/assets/8aee1424-d6f8-4aef-83c4-0ce675caeda3" />
<img width="1919" height="867" alt="Screenshot 2025-12-15 135228" src="https://github.com/user-attachments/assets/a2120ffc-97fa-46ce-8249-5151c2c38309" />

|
 Main Dashboard / Upload 
 ![Uploading Screenshot 2025-12-15 135516.png…]()

|
|
:---:
|
:---:
|
|
*
(Image Placeholder)
<img width="1913" height="869" alt="Screenshot 2025-12-15 135636" src="https://github.com/user-attachments/assets/b64e75d6-8547-46df-a609-81ec43cab031" />

*
|
*
(Image Placeholder)
*
|
|
 Analysis Results & Heatmaps 
 <img width="1919" height="871" alt="Screenshot 2025-12-15 140308" src="https://github.com/user-attachments/assets/8f355871-8172-4f90-9cde-71676919da94" />

|
 PDF Report Generation 
 <img width="433" height="682" alt="Screenshot 2025-12-15 140322" src="https://github.com/user-attachments/assets/1ed761e4-f60b-45c6-81f1-3fc778b177c1" />

|
|
:---:
|
:---:
|
|
*
(Image Placeholder)
*
|
*
(Image Placeholder)
*
|
</details>
---
## ⚠️ Medical Disclaimer
**This application is for educational and research purposes only.** The AI-generated reports and diagnostics do not constitute a final medical diagnosis. Always consult with a qualified radiologist or healthcare professional before making any medical decisions.
---
## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/your-username/CHEST-X-RAY/issues) if you want to contribute.
Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/Manjunathdesai18/CHEST-X-RAY/issues) if you want to contribute.
1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request
## 📜 License
Distributed under the MIT License. See `LICENSE` for more information.
