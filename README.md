# SOLAR PANEL DIRT AND DEFECT DETECTION

## AI-Based Autonomous Solar Panel Cleaning Robot

### Project Overview

This project focuses on developing an AI-based vision system
for an autonomous solar panel cleaning robot designed to
operate on solar panels inclined at 30 degrees.

The system uses a Convolutional Neural Network (CNN)
to classify solar panel images into three categories:

- Clean
- Dirt
- Defect

Based on the classification results, the system generates
appropriate cleaning and maintenance decisions.

The project aims to integrate computer vision, robotic
motion control, and a user interface to support automated
solar panel maintenance.

---

## Project Objectives

1. Detect dirt and debris on solar panels.
2. Identify damaged or defective solar panels.
3. Classify solar panel images using deep learning.
4. Generate automated cleaning and maintenance decisions.
5. Support robotic movement on a 30-degree inclined surface.
6. Integrate the vision system with robot motion control.
7. Develop a user interface for monitoring panel conditions.

---

## Technologies Used

- Python 3.11
- TensorFlow
- Keras
- OpenCV
- NumPy
- Convolutional Neural Networks (CNN)
- Visual Studio Code
- Git and GitHub

---

## Dataset

A custom dataset containing 36 solar panel images
was prepared for training the CNN model.

| Category | Number of Images |
|----------|------------------|
| Clean | 9 |
| Dirt | 17 |
| Defect | 10 |
| Total | 36 |

### Dataset Organization

The dataset is organized into three folders:

- clean/
- dirt/
- defect/

Each folder contains images corresponding to
its respective category.

---

## Project Modules

### 1. Robot Vision and Dirt Detection

The vision module analyzes solar panel images using
a CNN-based classification model.

The system classifies images into:

- Clean
- Dirt
- Defect

OpenCV-based image processing is also explored
for identifying contamination regions.

The classification output is used to generate
cleaning and maintenance decisions.

### 2. Robot Motion Control

The proposed robotic system is designed to operate
on a solar panel inclined at 30 degrees.

The motion-control subsystem is intended to:

- Control robot movement
- Navigate the inclined solar panel
- Activate the cleaning mechanism
- Respond to commands from the vision system

Hardware integration and incline testing are
part of the ongoing development.

### 3. User Interface

The proposed user interface will display:

- Solar panel condition
- Dirt detection status
- Defect detection status
- Cleaning requirements
- Maintenance alerts
- Robot operational status

---

## System Workflow

1. Capture a solar panel image.
2. Resize and preprocess the image.
3. Pass the image through the CNN model.
4. Classify the image as Clean, Dirt, or Defect.
5. Generate the corresponding action.
6. Provide the decision to the robot-control system.

### System Architecture

Camera Input
    |
    v
Image Preprocessing
    |
    v
CNN Classification
    |
    v
Clean / Dirt / Defect
    |
    v
Decision Generation
    |
    v
Robot Controller / Maintenance Alert

---

## Decision Logic

### Clean Panel

RESULT: CLEAN

ACTION: NO CLEANING REQUIRED

### Dirty Panel

RESULT: DIRT

ACTION: START CLEANING

LOCATION: FULL PANEL

### Defective Panel

RESULT: DEFECT

ACTION: MAINTENANCE REQUIRED

LOCATION: FULL PANEL

Note: FULL PANEL is currently used as a
panel-level action recommendation.

Precise dirt and defect localization is
still under development.

---

## Project Structure

SOLAR-PANEL-DIRT-AND-DEFECT-DETECTION/

    clean/
    dirt/
    defect/

    train_model.py
    predict.py
    localization.py
    zone_detection.py
    final_vision_module.py

    requirements.txt
    README.md

The trained model file is generated locally
and is not included in this repository.

---

## Trained CNN Model

The CNN model was developed using TensorFlow
and Keras.

### Model Categories

- Clean
- Dirt
- Defect

### Model File

Filename: solar_panel_model.keras

Model Size: Approximately 63.6 MB

The trained model file is not uploaded to
this GitHub repository.

However, the complete training code and
dataset are available.

The model can be generated locally by
running the training script.

### Generate the Model

Run:

    py -3.11 train_model.py

After training, the model will be saved as:

    solar_panel_model.keras

The trained model can then be used for
image classification.

---

## Installation

### Step 1: Install Python

Install Python 3.11.

### Step 2: Clone Repository

    git clone https://github.com/samriddhi2026a-ops/SOLAR-PANEL-DIRT-AND-DEFECT-DETECTION.git

### Step 3: Open Project Folder

    cd SOLAR-PANEL-DIRT-AND-DEFECT-DETECTION

### Step 4: Install Dependencies

    py -3.11 -m pip install -r requirements.txt

---

## Model Training

To train the CNN model, run:

    py -3.11 train_model.py

The training script loads the dataset
and trains the CNN classifier.

After training, the model is saved in
Keras format.

---

## Running the Vision Module

Run:

    py -3.11 final_vision_module.py

Enter the image path when prompted.

### Example Inputs

Clean Image:

    clean/clean1.jpg

Dirt Image:

    dirt/dirt3.jpg

Defect Image:

    defect/defect9.jpg

The program predicts the panel condition
and displays the recommended action.

Note: Some scripts currently contain
local Windows file paths.

These paths may need to be updated
according to the user's system.

---

## Model Performance

The CNN model achieved 100% training
accuracy during initial experimentation.

However, the dataset contains only
36 images.

Training accuracy does not represent
accuracy on unseen images.

The current model is a proof of concept.

Additional data collection, validation,
and testing are required before
real-world deployment.

---

## Current Implementation Status

### Completed

- Dataset collection
- Dataset organization
- CNN model development
- CNN model training
- Image classification
- OpenCV image-processing experiments
- Cleaning and maintenance decision logic
- Python-based vision prototype

### Under Development

- Accurate dirt localization
- Accurate defect localization
- Live camera integration
- Robot motion-control integration
- 30-degree inclined panel navigation
- Cleaning mechanism integration
- User interface integration
- Real-time autonomous operation

---

## Future Enhancements

1. YOLO-based object detection.
2. Precise dirt and defect localization.
3. Real-time camera-based detection.
4. Improved classification accuracy.
5. Larger and more diverse datasets.
6. Automated robot cleaning commands.
7. Robot navigation on inclined surfaces.
8. Live monitoring dashboard.
9. Hardware and software integration.
10. Real-world performance testing.

---

## Applications

- Solar panel maintenance
- Automated solar panel cleaning
- Solar farm monitoring
- Defect identification
- Robotic inspection systems
- Renewable energy maintenance

---

## Project Contributor

**Samriddhi Srivastava**

AI/ML - Robot Vision and Dirt Detection

### Contribution

- Dataset preparation
- CNN model development
- Model training
- Image classification
- OpenCV-based localization experiments

###Project Status

AI-based solar panel image classification prototype developed.
Precise localization,robot motion control, and hardware integration are under development.
