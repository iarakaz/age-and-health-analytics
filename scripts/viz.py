import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path

def load_data():
    script_dir = Path(__file__).parent
    data_dir = script_dir.parent / 'data'
    
    aging_df = pd.read_csv(data_dir / 'aging_trajectories.csv')
    health_df = pd.read_csv(data_dir / 'health_metrics.csv')
    
    return aging_df, health_df

def create_visualization():
    script_dir = Path(__file__).parent
    outputs_dir = script_dir.parent / 'outputs'
    output_file = outputs_dir / 'dashboard.html'
    
    aging_df, health_df = load_data()
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            "Aging Trajectories (Male)",
            "Aging Trajectories (Female)",
            "Health Metrics Distribution",
            "BMI vs Blood Pressure by Age Group"
        ),
        vertical_spacing=0.15,
        horizontal_spacing=0.1
    )

    for rate in aging_df[aging_df['sex'] == 'M']['rate'].unique():
        for age_group in aging_df['age_group'].unique():
            data = aging_df[(aging_df['sex'] == 'M') & 
                          (aging_df['rate'] == rate) & 
                          (aging_df['age_group'] == age_group)]
            fig.add_trace(
                go.Scatter(
                    x=data['time'],
                    y=data['value'],
                    name=f"{rate}-{age_group}",
                    line=dict(
                        dash='solid' if rate == 'fast' else 'dash' if rate == 'medium' else 'dot'
                    ),
                    legendgroup='aging'
                ),
                row=1, col=1
            )

    for rate in aging_df[aging_df['sex'] == 'F']['rate'].unique():
        for age_group in aging_df['age_group'].unique():
            data = aging_df[(aging_df['sex'] == 'F') & 
                          (aging_df['rate'] == rate) & 
                          (aging_df['age_group'] == age_group)]
            fig.add_trace(
                go.Scatter(
                    x=data['time'],
                    y=data['value'],
                    name=f"{rate}-{age_group}",
                    line=dict(
                        dash='solid' if rate == 'fast' else 'dash' if rate == 'medium' else 'dot'
                    ),
                    legendgroup='aging',
                    showlegend=False
                ),
                row=1, col=2
            )

    for i, metric in enumerate(['blood_pressure', 'heart_rate', 'bmi']):
        fig.add_trace(
            go.Violin(
                x=[metric] * len(health_df),
                y=health_df[metric],
                name=metric.replace('_', ' ').title(),
                box_visible=True,
                meanline_visible=True,
                legendgroup='health'
            ),
            row=2, col=1
        )

    for age_group in health_df['age_group'].unique():
        data = health_df[health_df['age_group'] == age_group]
        fig.add_trace(
            go.Scatter(
                x=data['bmi'],
                y=data['blood_pressure'],
                mode='markers',
                name=age_group,
                legendgroup='bmi_bp',
                marker=dict(
                    size=8,
                    opacity=0.6
                )
            ),
            row=2, col=2
        )

    fig.update_layout(
        height=1200,
        width=1600,
        template="plotly_white",
        title={
            'text': "Comprehensive Aging and Health Analysis Dashboard",
            'y':0.98,
            'x':0.5,
            'xanchor': 'center',
            'yanchor': 'top',
            'font': dict(size=24)
        },
        legend=dict(
            title_font_family="Arial",
            font=dict(size=12),
            bgcolor="rgba(255, 255, 255, 0.9)",
            bordercolor="Gray",
            borderwidth=1,
            yanchor="top",
            y=1,
            xanchor="left",
            x=1.02,
            tracegroupgap=20,
            groupclick="toggleitem",
            orientation="v",
            itemsizing="constant",
            itemwidth=30,
        ),
        hoverlabel=dict(
            bgcolor="white",
            font_size=14,
            font_family="Arial"
        ),
        margin=dict(t=150, b=100, l=80, r=200),
        showlegend=True
    )

    fig.update_xaxes(
        title_font=dict(size=14),
        tickfont=dict(size=12),
        showgrid=True,
        gridwidth=0.5,
        gridcolor='rgba(128, 128, 128, 0.2)'
    )
    
    fig.update_yaxes(
        title_font=dict(size=14),
        tickfont=dict(size=12),
        showgrid=True,
        gridwidth=0.5,
        gridcolor='rgba(128, 128, 128, 0.2)',
        title_standoff=20
    )

    fig.update_xaxes(title_text="Time (arbitrary units)", row=1, col=1)
    fig.update_xaxes(title_text="Time (arbitrary units)", row=1, col=2)
    fig.update_xaxes(title_text="Metric Type", row=2, col=1)
    fig.update_xaxes(title_text="BMI", row=2, col=2)
    
    fig.update_yaxes(title_text="Aging trajectory", row=1, col=1)
    fig.update_yaxes(title_text="Aging trajectory", row=1, col=2)
    fig.update_yaxes(title_text="Value", row=2, col=1)
    fig.update_yaxes(title_text="Blood Pressure", row=2, col=2)

    fig.add_annotation(
        text="Comprehensive analysis of aging patterns and health metrics across different demographics",
        xref="paper", yref="paper",
        x=0.5, y=1.05,
        showarrow=False,
        font=dict(size=14, color="gray"),
        xanchor="center"
    )
    fig.add_annotation(
        text="Interactive visualization of aging trajectories across different demographic groups",
        xref="paper", yref="paper",
        x=0.5, y=1.02,
        showarrow=False,
        font=dict(size=14, color="gray"),
        xanchor="center"
    )

   
    outputs_dir.mkdir(parents=True, exist_ok=True)
    
    fig.write_html(output_file)

if __name__ == "__main__":
    create_visualization()
