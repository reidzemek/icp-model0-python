import numpy as np
from sklearn.neighbors import KDTree

class BuildKDTree:
    """
    Construct a k-dimensional tree datastructure for a given target point cloud.

    This class includes methods for reading a point cloud from a binary SRAM image file,
    generating a k-d tree datastructure and writing said datastructure to another binary
    SRAM image file.

    Attributes:
        Q (ndarray): 3D target point cloud of shape ((# points in Q)^2, 3) where each
            coordinate value is stored as a 16-bit unsigned integer representing the bit
            pattern of a float16 value.
    """

    def __init__(self):
        self.Q = None

    def read(self, filename):
        """
        Read the target point cloud data from binary SRAM image file.

        Reads point cloud data from a binary SRAM image file with 16 float16 values per
        line. Data is read row-wise where the first row contains X coords, the second
        row Y coords, and the third row Z coords, with the pattern repeating (X, Y, Z)
        for subsequent rows. Data is stored as uint16 values in a numpy array.

        Args:
            filename (str):
                Name of the binary SRAM image file.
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
        data = np.vstack([rows[a] for a in range(max_addr+1)])

        # De-interleave rows back into X, Y, Z
        n_blocks = data.shape[0] // 3
        xs = data[0::3, :]
        ys = data[1::3, :]
        zs = data[2::3, :]

        # Flatten and stack into (N, 3)
        self.Q = np.stack([xs.ravel(), ys.ravel(), zs.ravel()], axis=1)

    def execute(self) -> tuple[KDTree, np.ndarray]:
        """
        Build k-d tree data structure.

        RETURN VALUE IS TEMPORARY FOR NOW (SEE TODOs)
        
        Returns:
            Q_tree (tuple[KDTree, ndarray]):
                A tuple containing:
                - KDTree: The k-d tree constructed using self.Q.
                - ndarray: The original point cloud self.Q used to build the tree.
        """

        # TODO construct k-d tree based on required binary SRAM image format
        #      (will require new attributes)

        # Construct the k-d tree
        tree = KDTree(self.Q)

        return tree, self.Q
    
    def write(self, filename):
        """
        Write the k-d tree datastructure to a binary SRAM image file.

        Args:
            filename (str): Name of the binary SRAM image file.
        """
        
        # TODO define format for binary SRAM image of the k-d tree datastructure
        #      (determined largely based on a DRRA-2 compatible search algorithm)

class FindNearestPoints:
    """
    For each point in a source point cloud (P), find the nearest point in a target point
    cloud (Q), where the target point cloud is a k-d tree datastructure to enable
    efficient nearest-neighbor queries.

    WILL PROBABLY NEED ADDITIONAL ATTRIBUTES (See TODOs)

    Attributes:
        P (ndarray): 3D source point cloud of shape ((# points in P)^2, 3) where each
            coordinate value is stored as a 16-bit unsigned integer representing the bit
            pattern of a float16 value.
        Q_nearest (ndarray): 3D point cloud of shape ((# points in P)^2, 3) with the
            nearest target points to each point in the source point cloud (P) where each
            coordinate value is stored as a 16-bit unsigned integer representing the bit 
            pattern of a float16 value.
    """

    def __init__(self):
        self.P = None
        self.Q_nearest = None

    def read(self, filename):
        """
        Read the source point cloud data (P) and the k-d tree datastructure for the
        target point cloud (Q).

        DETAILED DESCRIPTION IS TEMPORARY FOR NOW (See TODOs)

        Reads source point cloud data from a binary SRAM image file with 16 float16
        values per line. Data is read row-wise where the first row contains X coords,
        the second row Y coords, and the third row Z coords, with the pattern repeating
        (X, Y, Z) for subsequent rows. Data is stored as uint16 values in a numpy array.

        Args:
            filename (str): Name of the binary SRAM image file.
        """

        # TODO define format for binary SRAM image of the k-d tree datastructure
        #      (determined largely based on a DRRA-2 compatible search algorithm)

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
        data = np.vstack([rows[a] for a in range(max_addr+1)])

        # De-interleave rows back into X, Y, Z
        n_blocks = data.shape[0] // 3
        xs = data[0::3, :]
        ys = data[1::3, :]
        zs = data[2::3, :]

        # Flatten and stack into (N, 3)
        self.P = np.stack([xs.ravel(), ys.ravel(), zs.ravel()], axis=1)

    def execute(self, Q_tree: tuple[KDTree, np.ndarray]):
        """
        For each point in the source point cloud (P), find the nearest point in the
        target point cloud (Q).

        ARGUMENTS ARE TEMPORARY FOR NOW (See TODOs)

        Args:
            Q_tree (tuple[KDTree, ndarray]):
                A tuple containing:
                - KDTree: The k-d tree constructed using self.Q.
                - ndarray: The original point cloud self.Q used to build the tree.
        """

        # Query nearest neighbor in Q for each point in P
        idx = Q_tree[0].query(self.P, k=1)[1]

        # Extract nearest points in Q
        self.Q_nearest = Q_tree[1][idx.ravel()]

    def write(self, filename):
        """
        Writes the nearest points point cloud (Q_nearest) to an SRAM image file.
        
        The point cloud data is written twice consecutively, once for each datapath.

        Writes point cloud data to a binary SRAM image file with 16 float16 values per
        line. Data is written row-wise where the first row contains X coords, the second
        row Y coords, the third row Z coords, with the pattern repeating (X, Y, Z) for
        subsequent rows.

        Args:
            filename (str): Name of the binary SRAM image file.
        """

        # Extract coordinates and reshape for the SRAM file
        pc_x = self.Q_nearest[:, 0].reshape(-1, 16)
        pc_y = self.Q_nearest[:, 1].reshape(-1, 16)
        pc_z = self.Q_nearest[:, 2].reshape(-1, 16)

        # Interleave each axis' coordinates
        pc_interleaved = np.zeros((pc_x.shape[0] * 3, pc_x.shape[1]), dtype=np.uint16)
        for i in range(pc_x.shape[0]):
            row_start = i * 3
            pc_interleaved[row_start, :]     = pc_x[i, :]
            pc_interleaved[row_start + 1, :] = pc_y[i, :]
            pc_interleaved[row_start + 2, :] = pc_z[i, :]

        # Convert to 16-bit binary strings
        bin_cells = np.vectorize(lambda x: format(x, '016b'))(pc_interleaved)

        # Concatenate each row
        bin_rows = [''.join(row) for row in bin_cells]

        # Write to file twice consecitively
        with open(filename, 'w') as f:
            for addr, row in enumerate(bin_rows + bin_rows):
                f.write(f"{addr} {row}\n")

class Utilities:
    """
    Utilities to manipulate SRAM image files.
    
    Attributes:
        data (dict[int, str]): Dictionary mapping each address to its binary string row.
    """

    def __init__(self):
        self.data = {}

    def read(self, filename):
        """
        Read the SRAM image file.

        Args:
            filename (str): Name of the SRAM image file.
        """

        self.data.clear()
        with open(filename, "r") as f:
            for line in f:
                addr_str, binary_str = line.strip().split(maxsplit=1)
                addr = int(addr_str)
                self.data[addr] = binary_str

    def split(self, split_addr):
        """
        Split the data into two dictionaries at the given address.

        Args:
            split_addr (int): Addresses less than this go into the first dict, addresses
                greater than of equal go into the second dict.

        Returns:
            tuple[dict[int, str], dict[int, str]]: First and second parts of the data.
        """

        first = {k: v for k, v in self.data.items() if k < split_addr}
        second = {k: v for k, v in self.data.items() if k >= split_addr}
        return (first, second)
    
    def write(self, filename, data: dict[int, str]):
        """
        Write a dictionary of address to binary string mappings to an SRAM image file.

        Args:
            filename (str): Name of the SRAM image file.
            data (dict[int, str]): Dictionary to write.
        """

        min_addr = min(data.keys())
        with open(filename, "w") as f:
            for addr in sorted(data.keys()):
                rebased_addr = addr - min_addr
                f.write(f"{rebased_addr} {data[addr]}\n")
