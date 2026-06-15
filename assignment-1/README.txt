# README

## Setup

Create and activate a Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Dataset

Place the input `.vti` dataset inside a `data` directory located in the same folder as the Python script.

Example:

```text
project_folder/
│
├── code_3.py
├── requirements.txt
├── data/
│   └── Isabel_2D.vti
└── ...
```

## Running the Program

Run the script using:

```bash
python3 code_3.py <input_vti_file> <isovalue>
```

Example:

```bash
python3 code_3.py data/Isabel_2D.vti -500
```

## Output

The program generates a `.vtp` file containing the extracted isocontour.

The generated `.vtp` file can be opened and visualized using ParaView.

