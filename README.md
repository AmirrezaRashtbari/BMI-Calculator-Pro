# BMI Calculator Pro

A polished desktop BMI calculator built with Python and Tkinter. It supports metric and imperial measurements, classifies adult BMI values, and stores a local calculation history in SQLite.

**Author:** Amirreza Rashtbari

## Features

- Clean desktop interface built with Tkinter
- Metric (kg/cm) and imperial (lb/in) input
- BMI calculation and adult category classification
- Healthy adult reference-weight range for the entered height
- Local SQLite history (stored on your computer)
- Input validation and helpful error messages
- Unit tests for the calculation engine
- No third-party Python packages required

## Requirements

- Python 3.10 or newer
- Tkinter (usually bundled with desktop Python distributions)
- SQLite (included with Python)

On some Linux distributions, Tkinter may need to be installed separately (for example, `python3-tk`).

## Run

```bash
git clone https://github.com/AmirrezaRashtbari/BMI-Calculator-Pro.git
cd BMI-Calculator-Pro
python main.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
BMI-Calculator-Pro/
├── bmi_calculator/
│   ├── __init__.py
│   ├── app.py
│   ├── core.py
│   └── database.py
├── tests/
│   └── test_core.py
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Data and privacy

Calculation history is stored locally in `~/.bmi_calculator_pro.db`. The application does not transmit measurements to a server.

## BMI interpretation

For adults, the app uses these commonly used BMI ranges:

| BMI | Category |
|---:|---|
| Below 18.5 | Underweight |
| 18.5–24.9 | Normal weight |
| 25.0–29.9 | Overweight |
| 30.0–34.9 | Obesity class I |
| 35.0–39.9 | Obesity class II |
| 40.0 or above | Obesity class III |

BMI is a screening measure. It does not directly measure body fat and may not be appropriate for children, teens, pregnant people, or every adult. Interpret results with a qualified healthcare professional when needed.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
