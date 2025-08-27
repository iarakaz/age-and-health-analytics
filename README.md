# Age and Health Analytics Dashboard

This project generates and visualizes aging trajectories and health metrics data using Python and Plotly. It creates an interactive dashboard showing the relationships between aging patterns, health indicators, and demographic factors.

## Features

- Aging trajectories visualization by sex and age group
- Health metrics analysis (Blood Pressure, Heart Rate, BMI)
- Interactive plots with Plotly
- Data generation with controlled randomness
- Professional-grade visualization dashboard

## Project Structure

```
.
├── data/            # Data storage directory
├── outputs/         # Generated visualizations
└── scripts/
    ├── data_gen.py # Data generation script
    └── viz.py      # Visualization script
```

## Usage

1. Generate the data:
```bash
python scripts/data_gen.py
```

2. Create the visualization:
```bash
python scripts/viz.py
```

The dashboard will be generated as `outputs/dashboard.html`

## Visualizations

1. **Aging Trajectories**
   - Separate plots for males and females
   - Different aging rates (slow, medium, fast)
   - Age group variations

2. **Health Metrics Distribution**
   - Violin plots for Blood Pressure, Heart Rate, and BMI
   - Box plots with mean lines

3. **BMI vs Blood Pressure**
   - Scatter plot by age group
   - Interactive hover information

## Dependencies

- pandas
- numpy
- plotly

## License

MIT License
