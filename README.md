
# Galaxy Classification Using CNNs

A beginner-friendly machine learning and computer vision project for deep-space observation.

## Project Goal
Train a Convolutional Neural Network (CNN) to classify galaxy images into:
- Spiral
- Elliptical
- Irregular

## Technologies
- Python
- TensorFlow / Keras
- OpenCV
- NumPy
- Matplotlib

## Suggested Dataset
Galaxy Zoo:
https://www.zooniverse.org/projects/zookeeper/galaxy-zoo

## Install Requirements

```bash
pip install -r requirements.txt
```

## Project Structure

```text
galaxy_classification_project/
│
├── data/
│   ├── train/
│   └── test/
│
├── models/
├── outputs/
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   └── visualize.py
│
├── requirements.txt
└── README.md
```

## Run Training

```bash
python src/train.py
```

## Run Prediction

```bash
python src/predict.py
```

## Example Research Topics
- CCD vs CMOS cameras
- Infrared astronomy
- CNNs in astronomy
- Galaxy classification
- Deep-space computer vision

## Future Improvements
- Transfer learning with ResNet50
- Data augmentation
- Real-time telescope pipelines
- Object detection with YOLO
