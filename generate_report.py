from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

def generate_pdf(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    # Title
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, height - 50, "Comprehensive Project Report")
    
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 70, "Subject: Brain Tumor MRI Classification")
    c.drawString(50, height - 85, "Author: ssprojects2005")
    c.drawString(50, height - 100, "Date: May 16, 2026")
    c.line(50, height - 110, width - 50, height - 110)

    y = height - 140

    sections = [
        ("1. Introduction", 
         "The identification and classification of brain tumors using Magnetic Resonance Imaging (MRI) is a critical task in neuro-oncology. Manual interpretation is time-consuming and subject to inter-observer variability. This project aims to leverage Deep Learning to provide an automated, high-precision tool for classification."),
        
        ("2. Dataset Analysis", 
         "The project utilizes the 'Brain Tumor MRI Dataset.' Classes include Glioma (tumors in glial cells), Meningioma (arising from meninges), Pituitary, and No Tumor (healthy control group). Robust preprocessing ensures generalization across different scanners."),
        
        ("3. Preprocessing and Augmentation", 
         "Normalization and Resizing: Standardization to 224x224 pixels and scaling to [0, 1]. Data Augmentation: Applied rotation (15 deg), zoom (10%), and horizontal flips to prevent overfitting on medical data."),
        
        ("4. Model Architecture: MobileNetV2", 
         "We used MobileNetV2 pretrained on ImageNet. Rationale: Efficient for clinical environments without sacrificing accuracy. Custom Head: Global Average Pooling, 128-unit Dense (ReLU), 30% Dropout, and 4-unit Softmax output."),
        
        ("5. Training Strategy", 
         "Optimizer: Adam (LR=0.001), Loss: Categorical Cross-Entropy, Batch Size: 32, Validation Split: 20%. The strategy focuses on stable convergence and high categorical accuracy."),
        
        ("6. Evaluation Metrics", 
         "Prioritizing Recall (Sensitivity) to minimize missed diagnoses (False Negatives). Metrics include Confusion Matrix, Precision, and ROC-AUC curves for multi-class reliability."),
        
        ("7. Conclusion and Future Work", 
         "The project demonstrates a robust end-to-end medical AI pipeline. Future work includes Grad-CAM for explainability (XAI), ensemble learning, and integration into hospital DICOM systems.")
    ]

    for title, content in sections:
        if y < 100:
            c.showPage()
            y = height - 50
        
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, y, title)
        y -= 20
        
        c.setFont("Helvetica", 10)
        # Word wrap logic
        words = content.split(' ')
        line = ""
        for word in words:
            if len(line + word) < 95:
                line += word + " "
            else:
                c.drawString(60, y, line)
                y -= 15
                line = word + " "
        c.drawString(60, y, line)
        y -= 30

    c.save()
    print(f"Detailed PDF report saved as {filename}")

if __name__ == "__main__":
    generate_pdf("Project_Report.pdf")
