# README

## Setup

Create and activate a Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the vtk library:

```bash
pip install vtk
```

## Running the Program

Run the script using:

```bash
python3 question1.py data/Isabel_2D.vti <isovalue>
```

Example:

```bash
python3 question1.py data/Isabel_2D.vti 200
```

## Output

The program generates a `.vtp` file containing the extracted isocontour.

The generated `.vtp` file can be opened and visualized using ParaView.

