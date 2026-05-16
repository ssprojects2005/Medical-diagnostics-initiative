# Brain Tumor MRI Classification 🧠

This project implements a Deep Learning system to classify brain tumor MRI scans into four categories: Glioma, Meningioma, No Tumor, and Pituitary.

## 🚀 Getting Started

### 1. Download the Dataset
The project uses the [Brain Tumor MRI Dataset](https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset) from Kaggle.
1. Download the ZIP file.
2. Extract it into the `medical-project/dataset/` directory.
   - Your structure should look like: `medical-project/dataset/Training/glioma/...`

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Notebook
Open `brain_tumor_classification.ipynb` in Jupyter Notebook or VS Code to train and evaluate the model.

### 4. How to use the Demo
You can now run predictions on any MRI image using the standalone demo script:
```bash
python demo_predict.py path/to/your/image.jpg
```
*Note: Make sure `brain_tumor_model.h5` is in the same directory.*

## 🛠️ Tech Stack
- **Python**
- **TensorFlow/Keras** (Transfer Learning with ResNet50)
- **OpenCV** (Image Preprocessing)
- **Matplotlib/Seaborn** (Visualizations)

## 📊 Methodology
1. **Data Augmentation**: Rotation, Zoom, and Horizontal Flip to expand the small dataset.
2. **Transfer Learning**: Using ResNet50 pretrained on ImageNet as the feature extractor.
3. **Evaluation**: Using Accuracy, Confusion Matrix, and ROC-AUC curves to ensure high diagnostic reliability.
