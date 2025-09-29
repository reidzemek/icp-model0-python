import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

class PointCloud:
    """
    Generate, manipulate and plot 3D point clouds.

    This class includes methods for generating the point clouds, adding noise, applying
    random transformations, visualization, and reading/writing point clouds to/from
    binary SRAM image files (float16).

    Args:
        n_points (int, optional, default=156): Size (width & height) of the square
            point cloud.
        range_val (int, optional, defailt=100): Numerical range of the cube containing
            the point cloud.
        mesh_ds_factor (int, optional, default=2): Downsample factor to go from the
            dense cloud to the point cloud.
        num_terms (int, optional, default=10): Number of harmonic components for the
            horizontal signal vectors. (more terms = more irregularity)
        seed (int or None, optional, default=None): Random number generator seed. If
            none, randomness is not fixed.
    
    Attributes:
        point_cloud (ndarray): 3D point cloud of shape (n_points^2, 3) centered at
            the origin.
        __mesh (ndarray, INTERNAL USE ONLY): Densely sampled point cloud of shape 
            (((n_points-1)*2+1)^2, 3), used in visualizations to draw surface mesh.
    """

    def __init__(self, n_points=156, range_val=100, mesh_ds_factor=2, num_terms=10,
                 seed=None):
        self.n_points = n_points
        self.range_val = range_val
        self.mesh_ds_factor = mesh_ds_factor
        self.num_terms = num_terms
        self.seed = seed

        self.point_cloud = None

        # Densely sampled point cloud (used in visualisations to draw surface mesh)
        self.__mesh = None


    def generate_point_cloud(self):
        """
        Generate a point cloud by first generating a dense point cloud and downsampling
        according to mesh_ds_factor to give the final point cloud.

        The 3-dimensional surface on which the point cloud lies is generates using a
        stocastic harmonic function.
        """

        if self.seed is not None:
            np.random.seed(self.seed)

        # Time vector for horizontal axes (x & y)
        t = np.linspace(0, self.range_val, 
                        (self.n_points - 1) * self.mesh_ds_factor + 1)
        x = np.zeros_like(t)
        y = np.zeros_like(t)

        # Stocastically generate horizontal functions
        for k in range(1, self.num_terms + 1):
            for vec in (x, y):
                A = ((np.random.rand() * (np.sqrt(self.range_val / 2) / 3)) +
                    ((np.sqrt(self.range_val / 2) / 3))) * (1 / k)
                f = (np.random.rand() * (2 / self.range_val)) + 1 / (2 * self.range_val)
                phi = np.random.rand() * 2 * np.pi
                if np.random.rand() > 0.5:
                    vec += A * np.sin(2 * np.pi * f * t + phi)
                else:
                    vec += A * np.cos(2 * np.pi * f * t + phi)

        # Create a surface grid
        X, Y = np.meshgrid(t, t)
        Z = np.outer(x, y) / 2

        # Downsample the dense cloud coordinate grid
        X_ds = X[::self.mesh_ds_factor, ::self.mesh_ds_factor]
        Y_ds = Y[::self.mesh_ds_factor, ::self.mesh_ds_factor]
        Z_ds = Z[::self.mesh_ds_factor, ::self.mesh_ds_factor]

        # Flatten for the point cloud
        self.point_cloud = np.column_stack((X_ds.ravel(), Y_ds.ravel(), Z_ds.ravel()))

        # Flatten the dense cloud
        self.__mesh = np.column_stack((X.ravel(), Y.ravel(), Z.ravel()))

        # Center both point clouds
        self.point_cloud -= self.point_cloud.mean(axis=0)
        self.__mesh -= self.__mesh.mean(axis=0)

    def add_noise(self, range_scaling_factor=200):
        """
        Add gaussian noise to the point cloud.
        """

        noise_level = self.range_val / range_scaling_factor
        noise = noise_level * np.random.randn(*self.point_cloud.shape)
        self.point_cloud += noise
    
    def transform(self):
        """
        Apply a random transformation to the point cloud.
        """

        # Random rotation angles (in radians) for each axis
        angles = (np.random.rand(3) * np.deg2rad(30)) - np.deg2rad(15)

        # Rotation matrices
        Rx = np.array([[1, 0,                 0                 ],
                       [0, np.cos(angles[0]), -np.sin(angles[0])],
                       [0, np.sin(angles[0]),  np.cos(angles[0])]])

        Ry = np.array([[ np.cos(angles[1]), 0, np.sin(angles[1])],
                       [0,                  1, 0                ],
                       [-np.sin(angles[1]), 0, np.cos(angles[1])]])

        Rz = np.array([[np.cos(angles[2]), -np.sin(angles[2]), 0],
                       [np.sin(angles[2]),  np.cos(angles[2]), 0],
                       [0,                  0,                 1]])

        # Combined rotation matrix (ZYX order)
        R = Rz @ Ry @ Rx

        # Random translation vector in range [-range_val, +range_val]
        t = (np.random.rand(3) * 2 * self.range_val) - self.range_val

        # Apply transformation: rotate then translate
        self.point_cloud = (R @ self.point_cloud.T).T + t
        self.__mesh = (R @ self.__mesh.T).T + t

    def read(self, filename):
        """
        Read point cloud data from a binary SRAM image file.

        Reads a point cloud from a binary SRAM image file with 16 float16 values per
        line. Data is written row-wise where the first row contains X coordinates, the
        second row Y coordinates, the third row Z coordinates, and then the pattern
        repeats itself (X, Y, Z) for subsequent rows.

        Parameters:
            filename (str): Name of the binary SRAM image file.
        """
    
        # Dictionary to store rows by address
        rows = {}

        # Read file
        with open(filename, "r") as f:
            for line in f:
                addr_str, data_str = line.strip().split(" ", 1)
                addr = int(addr_str)
                # Split into 16-bit chunks
                vals = [int(data_str[i:i+16], 2) for i in range(0, len(data_str), 16)]
                rows[addr] = np.array(vals, dtype=np.uint16)

        # Sort rows by address
        max_addr = max(rows.keys())
        data = np.vstack([rows[a] for a in range(max_addr + 1)])

        # Interpret as float16 -> numerical conversion to numpy default (double)
        data = data.view(np.float16).astype(np.float64)

        # De-interleave rows back into X, Y, Z
        n_blocks = data.shape[0] // 3
        xs = data[0::3, :]
        ys = data[1::3, :]
        zs = data[2::3, :]

        # Flatten and stack into (N, 3)
        self.point_cloud = np.stack([xs.ravel(), ys.ravel(), zs.ravel()], axis=1)
        
    def write(self, filename):
        """
        Write point cloud data to a binary SRAM image file.

        Writes the point cloud to a binary SRAM image file with 16 float16 values per
        line. Data is written row-wise: the first row contains X coordinates, the second
        row Y coordinates, the third row Z coordinates, and then the pattern repeats
        itself (X, Y, Z) for subsequent rows.

        Parameters:
            filename (str): Name of the binary SRAM image file.
        """

        # Extract coordinates and reshape for the SRAM file
        pc_x = self.point_cloud[:, 0].reshape(-1, 16)
        pc_y = self.point_cloud[:, 1].reshape(-1, 16)
        pc_z = self.point_cloud[:, 2].reshape(-1, 16)

        # Interleave each axis' coordinates
        pc_interleaved = np.zeros((pc_x.shape[0] * 3, pc_x.shape[1]))
        for i in range(pc_x.shape[0]):
            row_start = i * 3
            pc_interleaved[row_start, :]     = pc_x[i, :]
            pc_interleaved[row_start + 1, :] = pc_y[i, :]
            pc_interleaved[row_start + 2, :] = pc_z[i, :]

        # Numerical conversion to float16
        pc_float16 = pc_interleaved.astype(np.float16)

        # Reinterpret bits as uint16
        pc_bits = pc_float16.view(np.uint16)

        # Convert to 16-bit binary strings
        bin_cells = np.vectorize(lambda x: format(x, '016b'))(pc_bits)

        # Concatenate each row
        bin_rows = [''.join(row) for row in bin_cells]

        # Write to file
        with open(filename, 'w') as f:
            for addr, row in enumerate(bin_rows):
                f.write(f"{addr} {row}\n")

    def plot(self):
        """
        Plots generated point clouds on the stochastic surface.
        Plots read point clouds directly.
        """

        if self.__mesh is not None:
            n_mesh = int(np.sqrt(self.__mesh.shape[0]))
            
            # Reshape for surface plotting
            X_surf = self.__mesh[:, 0].reshape(n_mesh, n_mesh)
            Y_surf = self.__mesh[:, 1].reshape(n_mesh, n_mesh)
            Z_surf = self.__mesh[:, 2].reshape(n_mesh, n_mesh)

        n_pc = int(np.sqrt(self.point_cloud.shape[0]))

        # Reshape downsampled points for plotting (optional, same as original MATLAB)
        X_pc = self.point_cloud[:, 0].reshape(n_pc, n_pc)
        Y_pc = self.point_cloud[:, 1].reshape(n_pc, n_pc)
        Z_pc = self.point_cloud[:, 2].reshape(n_pc, n_pc)

        # Create figure
        fig = plt.figure(figsize=(15, 15))
        ax = fig.add_subplot(111, projection='3d')
        ax.set_box_aspect([1,1,1])  # similar to axis equal

        # Plot surface with custom colormap
        if self.__mesh is not None:
            surf = ax.plot_surface(X_surf, Y_surf, Z_surf,
                                   edgecolor='none', cmap='gray', alpha=0.7, zorder=1)
            surf.set_facecolor(cm.viridis(np.linspace(0.2, 0.8, 256))[:, :3])

        # Plot downsampled points
        ax.scatter(X_pc, Y_pc, Z_pc + 0.0001*self.range_val, color='r', s=5, zorder=5)

        # Set view
        ax.view_init(elev=30, azim=55)
        ax.grid(True, which='both', linestyle='--', linewidth=0.5)

        # Compute global min/max for all axes
        if self.__mesh is not None:
            all_coords = np.concatenate([self.__mesh, self.point_cloud], axis=0)
        else:
            all_coords = self.point_cloud
        min_val = all_coords.min(axis=0)
        max_val = all_coords.max(axis=0)

        # Find the overall range and center
        ranges = max_val - min_val
        max_range = ranges.max()
        mid = (max_val + min_val) / 2

        # Set limits for equal scaling
        ax.set_xlim(mid[0] - max_range/2, mid[0] + max_range/2)
        ax.set_ylim(mid[1] - max_range/2, mid[1] + max_range/2)
        ax.set_zlim(mid[2] - max_range/2, mid[2] + max_range/2)

        # Labels and title
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.set_zlabel('z')
        ax.set_title('Point Cloud')
        
        plt.show()
