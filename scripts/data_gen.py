import pandas as pd
import numpy as np
from pathlib import Path

def generate_aging_trajectories():
    script_dir = Path(__file__).parent
    data_dir = script_dir.parent / 'data'
    output_file = data_dir / 'aging_trajectories.csv'

    n_timepoints = 100
    time = np.linspace(0, 10, n_timepoints)
    age_groups = ['young', 'middle', 'old']
    sexes = ['M', 'F']
    rates = ['slow', 'medium', 'fast']
    
    data = []
    
    for sex in sexes:
        for age_group in age_groups:
            for rate in rates:
                baseline = time
                
                if rate == 'slow':
                    trajectory = baseline * 0.5
                elif rate == 'medium':
                    trajectory = baseline
                else:
                    trajectory = baseline * 1.5
                    
                if age_group == 'young':
                    trajectory += 0
                elif age_group == 'middle':
                    trajectory += 2
                else:
                    trajectory += 4
                    
                trajectory += np.random.normal(0, 0.1, n_timepoints)
                
                for t, v in zip(time, trajectory):
                    data.append({
                        'time': t,
                        'value': v,
                        'sex': sex,
                        'age_group': age_group,
                        'rate': rate
                    })
    
    df = pd.DataFrame(data)
    data_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)

def generate_health_metrics():
    script_dir = Path(__file__).parent
    data_dir = script_dir.parent / 'data'
    output_file = data_dir / 'health_metrics.csv'

    n_subjects = 300
    age_groups = ['young', 'middle', 'old']
    sexes = ['M', 'F']
    
    data = []
    
    for sex in sexes:
        for age_group in age_groups:
            group_size = n_subjects // (len(sexes) * len(age_groups))
            
            if age_group == 'young':
                base_bp = 110
                base_hr = 70
                base_bmi = 22
            elif age_group == 'middle':
                base_bp = 120
                base_hr = 75
                base_bmi = 24
            else:
                base_bp = 130
                base_hr = 78
                base_bmi = 26
            
            for _ in range(group_size):
                bp = np.random.normal(base_bp, 10)
                hr = np.random.normal(base_hr, 8)
                bmi = np.random.normal(base_bmi, 3)
                
                data.append({
                    'sex': sex,
                    'age_group': age_group,
                    'blood_pressure': bp,
                    'heart_rate': hr,
                    'bmi': bmi,
                    'health_status': 'normal' if all([bp < 140, hr < 90, 18.5 < bmi < 30]) else 'attention'
                })
    
    df = pd.DataFrame(data)
    data_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)

if __name__ == "__main__":
    generate_aging_trajectories()
    generate_health_metrics()
