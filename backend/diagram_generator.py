"""
Dual Visualization System
Generates both AI images and programmatic diagrams (flowcharts, mindmaps, graphs)
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import textwrap
import time

try:
    from config import VISUALIZATIONS_DIR
except:
    VISUALIZATIONS_DIR = Path("visualizations")


class DiagramGenerator:
    """Generates flowcharts, mindmaps, and graphs programmatically"""
    
    def __init__(self):
        self.output_dir = Path(VISUALIZATIONS_DIR)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Professional color schemes
        self.colors = {
            'primary': '#3498db',      # Blue
            'secondary': '#2ecc71',    # Green
            'accent': '#e74c3c',       # Red
            'warning': '#f39c12',      # Orange
            'info': '#9b59b6',         # Purple
            'background': '#ecf0f1',   # Light gray
            'text': '#2c3e50'          # Dark blue-gray
        }
    
    def generate_flowchart(self, topic: str, steps: List[str]) -> str:
        """Generate a vertical flowchart showing process steps"""
        
        fig, ax = plt.subplots(figsize=(10, 12), facecolor='white')
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 12)
        ax.axis('off')
        
        # Title
        ax.text(5, 11.5, topic, ha='center', va='top', 
                fontsize=20, fontweight='bold', color=self.colors['text'])
        
        # Calculate positions for steps
        num_steps = min(len(steps), 8)  # Max 8 steps
        step_height = 9 / num_steps if num_steps > 0 else 0
        
        y_pos = 10.5
        
        for i, step in enumerate(steps[:8]):
            # Wrap text
            wrapped_text = '\n'.join(textwrap.wrap(step, width=30))
            
            # Determine box color (alternate colors)
            if i == 0:
                color = self.colors['primary']
            elif i == num_steps - 1:
                color = self.colors['accent']
            else:
                color = self.colors['secondary'] if i % 2 == 0 else self.colors['info']
            
            # Draw box
            box = FancyBboxPatch((1.5, y_pos - 0.8), 7, 0.7,
                                boxstyle="round,pad=0.05",
                                facecolor=color, edgecolor='white',
                                linewidth=2, alpha=0.9)
            ax.add_patch(box)
            
            # Add step number
            ax.text(2, y_pos - 0.45, f"{i+1}", ha='center', va='center',
                   fontsize=16, fontweight='bold', color='white',
                   bbox=dict(boxstyle='circle', facecolor=self.colors['text'], 
                            edgecolor='white', linewidth=2))
            
            # Add text
            ax.text(5, y_pos - 0.45, wrapped_text, ha='center', va='center',
                   fontsize=12, color='white', fontweight='bold')
            
            # Draw arrow to next step (if not last)
            if i < num_steps - 1:
                arrow = FancyArrowPatch((5, y_pos - 0.85), (5, y_pos - step_height + 0.05),
                                      arrowstyle='->', mutation_scale=30,
                                      color=self.colors['text'], linewidth=3)
                ax.add_patch(arrow)
            
            y_pos -= step_height
        
        # Add footer
        ax.text(5, 0.3, "Flowchart Diagram", ha='center', va='bottom',
               fontsize=10, style='italic', color=self.colors['text'], alpha=0.7)
        
        # Save
        filename = f"flowchart_{int(time.time())}.png"
        filepath = self.output_dir / filename
        plt.tight_layout()
        plt.savefig(filepath, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        
        print(f"✅ Flowchart generated: {filename}")
        return str(filepath)
    
    def generate_mindmap(self, topic: str, concepts: List[str]) -> str:
        """Generate a radial mindmap with central topic and branching concepts"""
        
        fig, ax = plt.subplots(figsize=(12, 12), facecolor='white')
        ax.set_xlim(-6, 6)
        ax.set_ylim(-6, 6)
        ax.axis('off')
        
        # Central node (topic)
        center_circle = Circle((0, 0), 1, facecolor=self.colors['primary'],
                              edgecolor='white', linewidth=3, zorder=10)
        ax.add_patch(center_circle)
        
        # Wrap central text
        wrapped_topic = '\n'.join(textwrap.wrap(topic, width=15))
        ax.text(0, 0, wrapped_topic, ha='center', va='center',
               fontsize=14, fontweight='bold', color='white', zorder=11)
        
        # Branch concepts around the center
        num_concepts = min(len(concepts), 8)  # Max 8 concepts
        angles = np.linspace(0, 2 * np.pi, num_concepts, endpoint=False)
        
        branch_colors = [self.colors['secondary'], self.colors['info'], 
                        self.colors['warning'], self.colors['accent']]
        
        for i, (concept, angle) in enumerate(zip(concepts[:8], angles)):
            # Calculate position
            x = 3.5 * np.cos(angle)
            y = 3.5 * np.sin(angle)
            
            # Draw connection line
            line_color = branch_colors[i % len(branch_colors)]
            ax.plot([0.8 * np.cos(angle), 2.7 * np.cos(angle)],
                   [0.8 * np.sin(angle), 2.7 * np.sin(angle)],
                   color=line_color, linewidth=4, alpha=0.6, zorder=1)
            
            # Draw concept node
            concept_circle = Circle((x, y), 0.8, facecolor=line_color,
                                   edgecolor='white', linewidth=3, zorder=5, alpha=0.9)
            ax.add_patch(concept_circle)
            
            # Wrap concept text
            wrapped_concept = '\n'.join(textwrap.wrap(concept, width=12))
            ax.text(x, y, wrapped_concept, ha='center', va='center',
                   fontsize=11, fontweight='bold', color='white', zorder=6)
        
        # Title at top
        ax.text(0, 5.5, "Mind Map", ha='center', va='top',
               fontsize=18, fontweight='bold', color=self.colors['text'])
        
        # Save
        filename = f"mindmap_{int(time.time())}.png"
        filepath = self.output_dir / filename
        plt.tight_layout()
        plt.savefig(filepath, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        
        print(f"✅ Mindmap generated: {filename}")
        return str(filepath)
    
    def generate_comparison_chart(self, topic: str, items: List[str]) -> str:
        """Generate a comparison chart/table visualization"""
        
        fig, ax = plt.subplots(figsize=(12, 10), facecolor='white')
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # Title
        ax.text(6, 9.5, topic, ha='center', va='top',
               fontsize=20, fontweight='bold', color=self.colors['text'])
        
        # Calculate grid
        num_items = min(len(items), 6)
        item_height = 7 / num_items if num_items > 0 else 0
        
        y_pos = 9
        colors_cycle = [self.colors['primary'], self.colors['secondary'],
                       self.colors['info'], self.colors['warning']]
        
        for i, item in enumerate(items[:6]):
            # Wrap text
            wrapped_text = '\n'.join(textwrap.wrap(item, width=40))
            
            # Alternating colors
            color = colors_cycle[i % len(colors_cycle)]
            
            # Draw box
            box = FancyBboxPatch((1, y_pos - item_height + 0.2), 10, item_height - 0.3,
                                boxstyle="round,pad=0.05",
                                facecolor=color, edgecolor='white',
                                linewidth=2, alpha=0.8)
            ax.add_patch(box)
            
            # Add number badge
            badge = Circle((1.7, y_pos - item_height/2 + 0.05), 0.3,
                          facecolor=self.colors['text'], edgecolor='white', linewidth=2)
            ax.add_patch(badge)
            ax.text(1.7, y_pos - item_height/2 + 0.05, str(i+1),
                   ha='center', va='center', fontsize=14,
                   fontweight='bold', color='white')
            
            # Add text
            ax.text(3, y_pos - item_height/2 + 0.05, wrapped_text,
                   ha='left', va='center', fontsize=12,
                   color='white', fontweight='bold')
            
            y_pos -= item_height
        
        # Footer
        ax.text(6, 0.5, "Comparison Chart", ha='center', va='bottom',
               fontsize=10, style='italic', color=self.colors['text'], alpha=0.7)
        
        # Save
        filename = f"comparison_{int(time.time())}.png"
        filepath = self.output_dir / filename
        plt.tight_layout()
        plt.savefig(filepath, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        
        print(f"✅ Comparison chart generated: {filename}")
        return str(filepath)
    
    def generate_concept_hierarchy(self, topic: str, levels: Dict[str, List[str]]) -> str:
        """Generate a hierarchical tree diagram"""
        
        fig, ax = plt.subplots(figsize=(14, 10), facecolor='white')
        ax.set_xlim(0, 14)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # Title
        ax.text(7, 9.5, topic, ha='center', va='top',
               fontsize=20, fontweight='bold', color=self.colors['text'])
        
        # Root node
        root_box = FancyBboxPatch((5.5, 8.5), 3, 0.7,
                                 boxstyle="round,pad=0.05",
                                 facecolor=self.colors['primary'],
                                 edgecolor='white', linewidth=3)
        ax.add_patch(root_box)
        ax.text(7, 8.85, "Main Concept", ha='center', va='center',
               fontsize=14, fontweight='bold', color='white')
        
        # Level 1 nodes (if concepts provided)
        if levels and 'level1' in levels:
            concepts = levels['level1'][:4]  # Max 4
            spacing = 12 / len(concepts)
            
            for i, concept in enumerate(concepts):
                x = 1 + (i * spacing) + spacing/2
                
                # Draw connecting line
                ax.plot([7, x], [8.5, 7], color=self.colors['text'],
                       linewidth=2, alpha=0.5, zorder=1)
                
                # Draw node
                node_box = FancyBboxPatch((x-0.8, 6.6), 1.6, 0.5,
                                         boxstyle="round,pad=0.05",
                                         facecolor=self.colors['secondary'],
                                         edgecolor='white', linewidth=2)
                ax.add_patch(node_box)
                
                wrapped = '\n'.join(textwrap.wrap(concept, width=12))
                ax.text(x, 6.85, wrapped, ha='center', va='center',
                       fontsize=10, fontweight='bold', color='white')
        
        # Save
        filename = f"hierarchy_{int(time.time())}.png"
        filepath = self.output_dir / filename
        plt.tight_layout()
        plt.savefig(filepath, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        
        print(f"✅ Hierarchy diagram generated: {filename}")
        return str(filepath)
    
    def auto_generate_diagram(self, topic: str, content: str, concepts: List[str]) -> str:
        """
        Automatically choose the best diagram type based on content
        """
        content_lower = content.lower()
        
        # Detect keywords for different diagram types
        process_keywords = ['step', 'process', 'procedure', 'method', 'how to', 'algorithm']
        comparison_keywords = ['compare', 'difference', 'versus', 'vs', 'types of', 'kinds of']
        hierarchy_keywords = ['structure', 'organization', 'levels', 'hierarchy', 'parts of']
        
        # Check for process/flowchart indicators
        if any(keyword in content_lower for keyword in process_keywords):
            # Extract steps from content
            steps = [c for c in concepts if len(c) < 100][:8]
            if not steps:
                steps = ["Start", "Process", "Analyze", "Complete"]
            return self.generate_flowchart(topic, steps)
        
        # Check for comparison indicators
        elif any(keyword in content_lower for keyword in comparison_keywords):
            items = concepts[:6] if concepts else ["Item 1", "Item 2", "Item 3"]
            return self.generate_comparison_chart(topic, items)
        
        # Check for hierarchy indicators
        elif any(keyword in content_lower for keyword in hierarchy_keywords):
            levels = {'level1': concepts[:4]} if concepts else {'level1': ["Component A", "Component B"]}
            return self.generate_concept_hierarchy(topic, levels)
        
        # Default: mindmap (most versatile)
        else:
            mindmap_concepts = concepts[:8] if concepts else ["Concept 1", "Concept 2", "Concept 3"]
            return self.generate_mindmap(topic, mindmap_concepts)
