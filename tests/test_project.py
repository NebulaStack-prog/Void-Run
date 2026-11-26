import unittest
import Void_Run as game

class MazeTests(unittest.TestCase):
    def test_coordinate_conversion(self):
        self.assertEqual(game.translate_maze_to_screen((3, 5)), (60, 100))
        self.assertEqual(game.translate_screen_to_maze((69, 119)), (3, 5))

    def test_custom_tile_size(self):
        point = (7, 9)
        self.assertEqual(game.translate_screen_to_maze(game.translate_maze_to_screen(point, 32), 32), point)

    def test_maze_dimensions(self):
        maze = game.PacmanGameController()
        self.assertEqual(len(maze.numpy_maze), maze.size[1])
        self.assertTrue(all(len(row) == maze.size[0] for row in maze.numpy_maze))

    def test_spawn_and_collectibles(self):
        maze = game.PacmanGameController()
        self.assertEqual(len(maze.ghost_spawns), 4)
        self.assertTrue(maze.cookie_spaces)
        for x, y in maze.cookie_spaces:
            self.assertEqual(maze.numpy_maze[y][x], 1)

    def test_pathfinder(self):
        path = game.Pathfinder([[1, 1, 1], [1, 1, 1], [1, 1, 1]]).get_path(0, 0, 2, 2)
        self.assertEqual(len(path), 4)
        self.assertEqual(path[-1], (2, 2))

    def test_score(self):
        renderer = game.GameRenderer.__new__(game.GameRenderer)
        renderer._score = 0
        renderer.add_score(5)
        self.assertEqual(renderer._score, 5)
