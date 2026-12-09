# Solar Panel Dirt and Defect Detection

## Project Overview

This project develops an AI-based vision system for an
autonomous solar panel cleaning robot designed to operate
on a 30-degree inclined solar panel.

## Objectives

- Detect dirt on solar panels
- Identify damaged or defective panels
- Classify panel conditions using CNN
- Generate cleaning and maintenance decisions
- Support integration with a robotic cleaning system

## Technologies Used

- Python
- TensorFlow
- OpenCV
- NumPy
- Convolutional Neural Networks (CNN)

## Dataset

The dataset contains 36 images:

- Clean: 9
- Dirt: 17
- Defect: 10

## Working Principle

1. Capture solar panel image
2. Process image using CNN
3. Classify as Clean, Dirt, or Defect
4. Generate the appropriate action

## Output

CLEAN:
No Cleaning Required

DIRT:
Start Cleaning

DEFECT:
Maintenance Required

## Project Modules

1. Robot Motion Control on 30-degree Inclination
2. Robot Vision and Dirt Detection
3. User Interface

## Current Status

The vision classification prototype has been implemented.
Robot hardware integration and precise defect localization
are further development tasks.
