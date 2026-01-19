import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple
try:
    # when package-imported
    from .config import VISUALIZATIONS_DIR, DPI, IMAGE_WIDTH, IMAGE_HEIGHT
except Exception:
    # direct run where backend/ is on sys.path
    from config import VISUALIZATIONS_DIR, DPI, IMAGE_WIDTH, IMAGE_HEIGHT


class VisualizationGenerator:
    """Creates various educational visualizations"""

    def __init__(self):
        self.output_dir = Path(VISUALIZATIONS_DIR)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.dpi = DPI
        self.figsize = (IMAGE_WIDTH / DPI, IMAGE_HEIGHT / DPI)

    def create_concept_map(
        self,
        central_concept: str,
        related_concepts: List[str],
        connections: List[Tuple[str, str]] = None
    ) -> Path:
        """Create a concept map visualization"""

        fig, ax = plt.subplots(figsize=self.figsize, dpi=self.dpi)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')

        # Central concept
        center = (5, 5)
        central_box = FancyBboxPatch(
            (center[0] - 1, center[1] - 0.5),
            2, 1,
            boxstyle="round,pad=0.1",
            edgecolor='darkblue',
            facecolor='lightblue',
            linewidth=2
        )
        ax.add_patch(central_box)
        ax.text(center[0], center[1], central_concept,
                ha='center', va='center', fontsize=14, fontweight='bold')

        # Related concepts in circle
        n = max(1, len(related_concepts))
        radius = 3
        for i, concept in enumerate(related_concepts):
            angle = 2 * np.pi * i / n
            x = center[0] + radius * np.cos(angle)
            y = center[1] + radius * np.sin(angle)

            box = FancyBboxPatch(
                (x - 0.8, y - 0.3),
                1.6, 0.6,
                boxstyle="round,pad=0.05",
                edgecolor='darkgreen',
                facecolor='lightgreen',
                linewidth=1.5
            )
            ax.add_patch(box)
            ax.text(x, y, concept, ha='center', va='center', fontsize=10)

            # Draw arrow from center to concept
            arrow = FancyArrowPatch(
                center, (x, y),
                arrowstyle='->,head_width=0.3,head_length=0.3',
                color='gray',
                linewidth=1.5,
                alpha=0.6
            )
            ax.add_patch(arrow)

        plt.title('Concept Map', fontsize=16, fontweight='bold', pad=20)

        output_path = self.output_dir / f"concept_map_{central_concept.replace(' ', '_')}.png"
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()

        return output_path

    def create_mathematical_plot(
        self,
        func_str: str,
        x_range: Tuple[float, float] = (-10, 10),
        title: str = "Mathematical Function"
    ) -> Path:
        """Create a plot for mathematical functions"""

        fig, ax = plt.subplots(figsize=self.figsize, dpi=self.dpi)

        x = np.linspace(x_range[0], x_range[1], 1000)

        # Safely evaluate function
        try:
            y = eval(func_str, {"np": np, "x": x})
            ax.plot(x, y, linewidth=2, color='darkblue', label=func_str)
        except Exception as e:
            print(f"Error plotting function: {e}")
            plt.close()
            return None

        ax.axhline(y=0, color='k', linewidth=0.5)
        ax.axvline(x=0, color='k', linewidth=0.5)
        ax.grid(True, alpha=0.3)
        ax.set_xlabel('x', fontsize=12, fontweight='bold')
        ax.set_ylabel('y', fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=16, fontweight='bold')
        ax.legend(fontsize=10)

        output_path = self.output_dir / f"math_plot_{title.replace(' ', '_')}.png"
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()

        return output_path

    def create_process_flowchart(
        self,
        steps: List[str],
        title: str = "Process Flow"
    ) -> Path:
        """Create a flowchart for process visualization"""

        fig, ax = plt.subplots(figsize=self.figsize, dpi=self.dpi)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, len(steps) * 2 + 2)
        ax.axis('off')

        box_width = 6
        box_height = 1.2
        x_center = 5

        for i, step in enumerate(steps):
            y = len(steps) * 2 - i * 2

            # Draw box
            box = FancyBboxPatch(
                (x_center - box_width/2, y - box_height/2),
                box_width, box_height,
                boxstyle="round,pad=0.1",
                edgecolor='darkblue',
                facecolor='lightblue',
                linewidth=2
            )
            ax.add_patch(box)

            # Add step number and text
            ax.text(x_center - box_width/2 + 0.5, y, f"{i+1}",
                   ha='center', va='center', fontsize=12, fontweight='bold',
                   bbox=dict(boxstyle='circle', facecolor='white', edgecolor='darkblue'))

            ax.text(x_center, y, step,
                   ha='center', va='center', fontsize=10, wrap=True)

            # Draw arrow to next step
            if i < len(steps) - 1:
                arrow = FancyArrowPatch(
                    (x_center, y - box_height/2 - 0.1),
                    (x_center, y - box_height/2 - 0.9),
                    arrowstyle='->,head_width=0.4,head_length=0.4',
                    color='darkblue',
                    linewidth=2
                )
                ax.add_patch(arrow)

        plt.title(title, fontsize=16, fontweight='bold', pad=20)

        output_path = self.output_dir / f"flowchart_{title.replace(' ', '_')}.png"
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()

        return output_path

    def create_comparison_chart(
        self,
        categories: List[str],
        item1_name: str,
        item1_values: List[float],
        item2_name: str,
        item2_values: List[float]
    ) -> Path:
        """Create a comparison bar chart"""

        fig, ax = plt.subplots(figsize=self.figsize, dpi=self.dpi)

        x = np.arange(len(categories))
        width = 0.35

        bars1 = ax.bar(x - width/2, item1_values, width, label=item1_name,
                       color='steelblue', edgecolor='darkblue', linewidth=1.5)
        bars2 = ax.bar(x + width/2, item2_values, width, label=item2_name,
                       color='coral', edgecolor='darkred', linewidth=1.5)

        ax.set_xlabel('Categories', fontsize=12, fontweight='bold')
        ax.set_ylabel('Values', fontsize=12, fontweight='bold')
        ax.set_title('Comparison Chart', fontsize=16, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(categories, rotation=45, ha='right')
        ax.legend(fontsize=10)
        ax.grid(axis='y', alpha=0.3, linestyle='--')

        plt.tight_layout()

        output_path = self.output_dir / f"comparison_{item1_name}_vs_{item2_name}.png"
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()

        return output_path

    def create_timeline(
        self,
        events: List[Dict[str, str]],
        title: str = "Timeline"
    ) -> Path:
        """Create a timeline visualization"""

        fig, ax = plt.subplots(figsize=(12, 6), dpi=self.dpi)
        ax.set_xlim(0.5, len(events) + 0.5)
        ax.set_ylim(-2, 2)
        ax.axis('off')

        # Draw timeline line
        ax.plot([0.5, len(events) + 0.5], [0, 0], 'k-', linewidth=2)

        for i, event in enumerate(events):
            x = i + 1
            y = 0.5 if i % 2 == 0 else -0.5

            # Draw marker
            ax.plot(x, 0, 'o', markersize=12, color='darkblue')

            # Draw line to text
            ax.plot([x, x], [0, y * 0.8], 'k--', linewidth=1, alpha=0.5)

            # Add event box
            bbox_props = dict(boxstyle='round,pad=0.5', facecolor='lightblue',
                            edgecolor='darkblue', linewidth=1.5)
            ax.text(x, y, f"{event.get('date','')}\n{event.get('event','')}",
                   ha='center', va='bottom' if y > 0 else 'top',
                   fontsize=9, bbox=bbox_props)

        plt.title(title, fontsize=16, fontweight='bold', pad=20)

        output_path = self.output_dir / f"timeline_{title.replace(' ', '_')}.png"
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()

        return output_path

    def create_hierarchy_diagram(
        self,
        hierarchy: Dict,
        title: str = "Hierarchy"
    ) -> Path:
        """Create a hierarchical organization chart"""

        fig, ax = plt.subplots(figsize=self.figsize, dpi=self.dpi)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')

        def draw_node(x, y, text, level):
            colors = ['lightcoral', 'lightyellow', 'lightgreen', 'lightblue']
            color = colors[min(level, len(colors)-1)]

            box = FancyBboxPatch(
                (x - 1, y - 0.4),
                2, 0.8,
                boxstyle="round,pad=0.08",
                edgecolor='darkblue',
                facecolor=color,
                linewidth=1.5
            )
            ax.add_patch(box)
            ax.text(x, y, text, ha='center', va='center', fontsize=9, fontweight='bold')

        def draw_hierarchy(node, x, y, width, level=0):
            if isinstance(node, str):
                draw_node(x, y, node, level)
            elif isinstance(node, dict):
                for key, value in node.items():
                    draw_node(x, y, key, level)

                    if isinstance(value, list):
                        n = len(value)
                        spacing = width / (n + 1)
                        for i, child in enumerate(value):
                            child_x = x - width/2 + spacing * (i + 1)
                            child_y = y - 2

                            # Draw connecting line
                            ax.plot([x, child_x], [y - 0.4, child_y + 0.4], 'k-', linewidth=1.5, alpha=0.6)

                            draw_hierarchy(child, child_x, child_y, width/n, level+1)

        draw_hierarchy(hierarchy, 5, 8, 8)
        plt.title(title, fontsize=16, fontweight='bold', pad=20)

        output_path = self.output_dir / f"hierarchy_{title.replace(' ', '_')}.png"
        plt.savefig(output_path, bbox_inches='tight', dpi=self.dpi)
        plt.close()

        return output_path
