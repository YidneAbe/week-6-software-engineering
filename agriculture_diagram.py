"""
Smart Agriculture Data Flow Diagram
File: agriculture_diagram.py
Description: Generates data flow diagram for AI-driven smart agriculture system
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle

def create_agriculture_diagram():
    fig, ax = plt.figure(figsize=(14, 10)), plt.gca()
    
    # Set background
    ax.set_facecolor('#f0f8f0')
    fig.patch.set_facecolor('#ffffff')
    
    # Title
    plt.title('AI-Driven Smart Agriculture System\nData Flow Architecture', 
              fontsize=16, fontweight='bold', pad=20)
    
    # Define positions for components
    components = {
        'Sensors': [(2, 8), '🛰️', '#4CAF50'],
        'IoT Gateway': [(6, 8), '📡', '#2196F3'],
        'Edge AI Processor': [(10, 8), '🤖', '#FF9800'],
        'Cloud Analytics': [(6, 5), '☁️', '#9C27B0'],
        'Farm Management': [(6, 2), '📊', '#F44336']
    }
    
    # Draw components
    for name, ((x, y), emoji, color) in components.items():
        # Main component box
        rect = FancyBboxPatch((x-1.5, y-0.5), 3, 1, 
                             boxstyle="round,pad=0.1",
                             facecolor=color, alpha=0.8,
                             edgecolor='black', linewidth=2)
        ax.add_patch(rect)
        
        # Emoji and text
        plt.text(x, y+0.2, emoji, fontsize=24, ha='center')
        plt.text(x, y-0.2, name, fontsize=10, ha='center', 
                fontweight='bold', color='white')
    
    # Data flow arrows with labels
    flows = [
        ('Sensors', 'IoT Gateway', 'Raw Sensor Data', '#4CAF50'),
        ('IoT Gateway', 'Edge AI Processor', 'Preprocessed Data', '#2196F3'),
        ('Edge AI Processor', 'Cloud Analytics', 'Processed Insights', '#FF9800'),
        ('Cloud Analytics', 'Farm Management', 'Actionable Recommendations', '#9C27B0'),
        ('Farm Management', 'Sensors', 'Control Commands', '#F44336')
    ]
    
    # Draw flow arrows
    for start, end, label, color in flows:
        start_pos = components[start][0]
        end_pos = components[end][0]
        
        # Adjust positions for better visualization
        if start == 'Farm Management' and end == 'Sensors':
            # Reverse flow with curved arrow
            ax.annotate('', xy=start_pos, xytext=end_pos,
                       arrowprops=dict(arrowstyle='->', color=color, 
                                      lw=2, shrinkA=15, shrinkB=15,
                                      connectionstyle="arc3,rad=0.3"))
        else:
            ax.annotate('', xy=end_pos, xytext=start_pos,
                       arrowprops=dict(arrowstyle='->', color=color, 
                                      lw=2, shrinkA=15, shrinkB=15))
        
        # Label position
        mid_x = (start_pos[0] + end_pos[0]) / 2
        mid_y = (start_pos[1] + end_pos[1]) / 2
        
        plt.text(mid_x, mid_y, label, fontsize=8, ha='center',
                bbox=dict(boxstyle="round,pad=0.3", facecolor='white', alpha=0.8))
    
    # Sensor details
    sensor_types = [
        'Soil Moisture', 'Temperature', 'Humidity', 
        'pH Sensors', 'Multispectral', 'Weather Station'
    ]
    
    for i, sensor in enumerate(sensor_types):
        plt.text(2, 6.5 - i*0.4, f'• {sensor}', fontsize=8, 
                ha='left', style='italic')
    
    # AI Processing details
    ai_tasks = [
        'Disease Detection',
        'Yield Prediction',
        'Irrigation Optimization',
        'Pest Control Alerts'
    ]
    
    for i, task in enumerate(ai_tasks):
        plt.text(10, 6.5 - i*0.4, f'• {task}', fontsize=8, 
                ha='left', style='italic')
    
    # Set limits and remove axes
    plt.xlim(0, 12)
    plt.ylim(0, 10)
    ax.set_xticks([])
    ax.set_yticks([])
    
    # Add legend
    legend_elements = [
        plt.Line2D([0], [0], color='#4CAF50', lw=4, label='Sensor Data Flow'),
        plt.Line2D([0], [0], color='#2196F3', lw=4, label='IoT Communication'),
        plt.Line2D([0], [0], color='#FF9800', lw=4, label='AI Processing'),
        plt.Line2D([0], [0], color='#9C27B0', lw=4, label='Analytics'),
        plt.Line2D([0], [0], color='#F44336', lw=4, label='Control Commands')
    ]
    
    plt.legend(handles=legend_elements, loc='lower center', 
               bbox_to_anchor=(0.5, -0.1), ncol=3)
    
    plt.tight_layout()
    plt.savefig('smart_agriculture_architecture.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("✅ Smart Agriculture Architecture Diagram Generated!")
    print("📁 Saved as: smart_agriculture_architecture.png")

if __name__ == "__main__":
    create_agriculture_diagram()