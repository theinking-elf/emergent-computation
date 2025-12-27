import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os

class Rule110:
    def __init__(self, size=100, steps=100):
        self.size = size
        self.steps = steps
        self.grid = np.zeros((steps, size), dtype=int)
        # Initialize first row randomly
        self.grid[0, np.random.randint(0, size)] = 1

    def step(self, row):
        """Compute the next row based on Rule 110."""
        prev = self.grid[row - 1]
        new_row = np.zeros_like(prev)
        for i in range(self.size):
            left = prev[i-1]
            center = prev[i]
            right = prev[(i+1)%self.size]
            pattern = (left << 2) | (center << 1) | right
            # Rule 110 mapping
            new_row[i] = 1 if pattern in [1,2,3,5,6] else 0
        self.grid[row] = new_row

    def run(self):
        for row in range(1, self.steps):
            self.step(row)
        return self.grid

def animate_gif(grid, save_path="rule_110.gif", interval=200):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    fig, ax = plt.subplots()
    ax.axis('off')
    img = ax.imshow(grid, cmap='binary', interpolation='nearest')

    def update(frame):
        img.set_data(grid[:frame+1])
        return (img,)

    ani = animation.FuncAnimation(fig, update, frames=grid.shape[0], interval=interval)
    ani.save(save_path, writer='pillow')
    plt.close()
    print(f"GIF saved to {save_path}")

if __name__ == "__main__":
    rule = Rule110(size=100, steps=100)
    grid = rule.run()
    save_path = os.path.join("cellular_automata", "outputs", "visualizations", "rule_110.gif")
    animate_gif(grid, save_path=save_path)
