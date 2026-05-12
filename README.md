# Employee Burnout Risk Predictor

A Streamlit web application that predicts employee burnout risk based on questionnaire responses. The app uses a machine learning model trained on synthetic data to assess burnout risk across different workplace issues.

## Features

- Interactive questionnaire covering 14 workplace issue categories
- Machine learning-based risk prediction (Low/Medium/High)
- Issue-specific risk assessment with percentage scores
- User-friendly Streamlit interface

## Issue Categories

- Workload & Time Pressure
- Emotional Exhaustion
- Motivation & Engagement
- Work-Life Balance
- Team Dynamics
- Leadership & Management
- Professional Growth
- Autonomy & Control
- Organizational Culture
- Harassment & Discrimination
- Ethical Concerns
- Job Security
- Physical Environment
- Retention Factors

## Prerequisites

- Python 3.8 or higher
- Virtual environment (already set up in `env12/`)

## Installation

1. Clone or download the project files to your local machine.

2. Navigate to the project directory:

   ```bash
   cd path/to/burnout
   ```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     env12\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source env12/bin/activate
     ```

4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Training the Model

Before running the app, you need to train the machine learning model:

```bash
python train.py
```

This will generate a `model.pkl` file containing the trained RandomForest classifier.

## Running the Application

1. Ensure the virtual environment is activated and dependencies are installed.

2. Run the Streamlit app:

   ```bash
   streamlit run app.py
   ```

3. Open your web browser and navigate to the URL displayed in the terminal (typically `http://localhost:8501`).

## Usage

1. Select an issue type from the dropdown menu.
2. Answer the relevant questions using the radio buttons.
3. Click the "Predict" button to see your burnout risk assessment.
4. Review the percentage score and risk level (Low/Medium/High).

## Project Structure

- `app.py`: Main Streamlit application
- `train.py`: Model training script
- `data_generator.py`: Synthetic data generation for training
- `questions.py`: Questionnaire definitions
- `issue_map.py`: Mapping of issues to question IDs
- `requirements.txt`: Python dependencies
- `env12/`: Virtual environment directory

## Model Details

- Algorithm: Random Forest Classifier
- Training Data: 2000 synthetic samples
- Features: 52 questionnaire responses (Q1-Q52)
- Output: Burnout risk prediction

## Contributing

Feel free to contribute by:

- Adding more questions or issue categories
- Improving the machine learning model
- Enhancing the user interface
- Adding data validation or error handling

## License

This project is open-source. Please check the license file for details.
