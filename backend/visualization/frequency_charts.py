"""
Frequency chart generation using matplotlib for CRYPTEXA
Server-side chart generation with academic color scheme
"""

import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for server-side generation
import matplotlib.pyplot as plt
import os
from datetime import datetime


# Academic color scheme
COLORS = {
    'primary_navy': '#0B1F3A',
    'secondary_teal': '#1FB6A6',
    'accent_cyan': '#4FD1C5',
    'muted_border': '#CBD5E1',
    'text_charcoal': '#1F2933'
}


def generate_frequency_chart(frequency_data, output_path):
    """
    Generate frequency distribution chart (server-side Python)
    
    Args:
        frequency_data (dict): Letter frequency dictionary (A-Z)
        output_path (str): Path to save the chart
    
    Returns:
        str: Path to saved chart file
    """
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Prepare data for plotting
    letters = sorted(frequency_data.keys())
    counts = [frequency_data[letter] for letter in letters]
    
    # Create figure with academic styling
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Create bar chart with navy bars
    bars = ax.bar(letters, counts, color=COLORS['primary_navy'], 
                   edgecolor=COLORS['secondary_teal'], linewidth=1.5)
    
    # Highlight bars with non-zero counts
    for i, (letter, count) in enumerate(zip(letters, counts)):
        if count > 0:
            bars[i].set_color(COLORS['secondary_teal'])
    
    # Styling
    ax.set_xlabel('Letters', fontsize=12, color=COLORS['text_charcoal'], fontweight='bold')
    ax.set_ylabel('Frequency', fontsize=12, color=COLORS['text_charcoal'], fontweight='bold')
    ax.set_title('Letter Frequency Distribution', fontsize=14, 
                 color=COLORS['primary_navy'], fontweight='bold', pad=20)
    
    # Grid styling
    ax.grid(True, alpha=0.3, linestyle='--', color=COLORS['muted_border'])
    ax.set_axisbelow(True)
    
    # Tick styling
    ax.tick_params(colors=COLORS['text_charcoal'])
    
    # Spine styling
    for spine in ax.spines.values():
        spine.set_edgecolor(COLORS['muted_border'])
        spine.set_linewidth(1.5)
    
    # Tight layout
    plt.tight_layout()
    
    # Save chart
    plt.savefig(output_path, dpi=150, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    plt.close()
    
    return output_path


def generate_comparison_chart(cipher_frequencies, output_path):
    """
    Generate comparison chart for multiple ciphers
    
    Args:
        cipher_frequencies (dict): Dictionary of {cipher_name: frequency_data}
        output_path (str): Path to save the chart
    
    Returns:
        str: Path to saved chart file
    """
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Create figure
    fig, ax = plt.subplots(figsize=(14, 7))
    
    letters = [chr(i) for i in range(ord('A'), ord('Z') + 1)]
    x = range(len(letters))
    width = 0.8 / len(cipher_frequencies)
    
    colors = [COLORS['primary_navy'], COLORS['secondary_teal'], 
              COLORS['accent_cyan'], COLORS['muted_border']]
    
    # Plot bars for each cipher
    for i, (cipher_name, freq_data) in enumerate(cipher_frequencies.items()):
        counts = [freq_data.get(letter, 0) for letter in letters]
        offset = (i - len(cipher_frequencies)/2) * width + width/2
        ax.bar([pos + offset for pos in x], counts, width, 
               label=cipher_name, color=colors[i % len(colors)],
               edgecolor='white', linewidth=0.5)
    
    # Styling
    ax.set_xlabel('Letters', fontsize=12, color=COLORS['text_charcoal'], fontweight='bold')
    ax.set_ylabel('Frequency', fontsize=12, color=COLORS['text_charcoal'], fontweight='bold')
    ax.set_title('Cipher Frequency Comparison', fontsize=14,
                 color=COLORS['primary_navy'], fontweight='bold', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(letters)
    ax.legend(loc='upper right')
    ax.grid(True, alpha=0.3, linestyle='--', color=COLORS['muted_border'], axis='y')
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    
    return output_path
