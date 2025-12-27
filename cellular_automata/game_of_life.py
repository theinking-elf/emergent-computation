import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os

class GameOfLife:
    def __init__(self, grid_size=(50, 50), random_seed=None, density=0.2):
        self.grid_size = grid_size
        if random_seed:
            np.random.seed(random_seed)
        self.grid = np.random.choice([0, 1], size=grid_size, p=[1-density, density])

    def step(self):
        """Compute one update of the Game of Life."""
        neighbors = sum(np.roll(np.roll(self.grid, i, 0), j, 1)
                        for i in (-1, 0, 1) for j in (-1, 0, 1)
                        if (i != 0 or j != 0))
        self.grid = ((neighbors == 3) | ((self.grid == 1) & (neighbors == 2))).astype(int)

    def run(self, steps=100):
        history = [self.grid.copy()]
        for _ in range(steps):
            self.step()
            history.append(self.grid.copy())
        return history

def animate_gif(history, save_path="game_of_life.gif", interval=200):
    # Ensure directory exists
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    fig, ax = plt.subplots()
    ax.axis('off')
    img = ax.imshow(history[0], cmap='binary')

    def update(frame):
        img.set_data(frame)
        return (img,)

    ani = animation.FuncAnimation(fig, update, frames=history, interval=interval)
    ani.save(save_path, writer='pillow')
    plt.close()
    print(f"GIF saved to {save_path}")

if __name__ == "__main__":
    gol = GameOfLife(grid_size=(50,50), density=0.3)
    history = gol.run(steps=100)
    save_path = os.path.join("cellular_automata", "outputs", "visualizations", "game_of_life.gif")
    animate_gif(history, save_path=save_path)
