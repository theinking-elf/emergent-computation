import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os

class LangtonsAnt:
    def __init__(self, grid_size=50, steps=100):
        self.grid_size = grid_size
        self.steps = steps
        self.grid = np.zeros((grid_size, grid_size), dtype=int)
        self.ant_pos = [grid_size//2, grid_size//2]
        self.ant_dir = 0  # 0=up,1=right,2=down,3=left
        self.history = []

    def turn_right(self):
        self.ant_dir = (self.ant_dir + 1) % 4

    def turn_left(self):
        self.ant_dir = (self.ant_dir - 1) % 4

    def move_forward(self):
        if self.ant_dir == 0:
            self.ant_pos[0] = (self.ant_pos[0]-1) % self.grid_size
        elif self.ant_dir == 1:
            self.ant_pos[1] = (self.ant_pos[1]+1) % self.grid_size
        elif self.ant_dir == 2:
            self.ant_pos[0] = (self.ant_pos[0]+1) % self.grid_size
        else:
            self.ant_pos[1] = (self.ant_pos[1]-1) % self.grid_size

    def step(self):
        x, y = self.ant_pos
        if self.grid[x, y] == 0:
            self.turn_right()
            self.grid[x, y] = 1
        else:
            self.turn_left()
            self.grid[x, y] = 0
        self.move_forward()
        self.history.append(self.grid.copy())

    def run(self):
        for _ in range(self.steps):
            self.step()
        return self.history

def animate_gif(history, save_path="langtons_ant.gif", interval=200):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    fig, ax = plt.subplots()
    ax.axis('off')
    img = ax.imshow(history[0], cmap='binary', interpolation='nearest')

    def update(frame):
        img.set_data(frame)
        return (img,)

    ani = animation.FuncAnimation(fig, update, frames=history, interval=interval)
    ani.save(save_path, writer='pillow')
    plt.close()
    print(f"GIF saved to {save_path}")

if __name__ == "__main__":
    ant = LangtonsAnt(grid_size=50, steps=200)
    history = ant.run()
    save_path = os.path.join("cellular_automata", "outputs", "visualizations", "langtons_ant.gif")
    animate_gif(history, save_path=save_path)
