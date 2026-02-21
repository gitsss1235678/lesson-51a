class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def print_k_distance_node_convert(root, k):
    # Print all nodes at distance k below the given root.
    ...
    if root is None or k <= 0:
        return
    
    if k == 0:
        print('root', data, end =' ')
        return
    
    print_k_distance_node_convert(left, k-1)
    print_k_distance_node_convert(right, k-1)

def print_k_distance_node_convert(prev, target, k):
    # Print all nodes at distance k from the target node.
    ...
    if prev is None:
        return -1
    
    if prev == target:
        print(f'Nodes at distance {k} from target ({target.data})')
        print_k_distance_node_convert(root, k)
        return 0
    
# Check if left subtree
if print_k_distance_node_convert(prev.left, target, k):

def lc1():
    if d1 + 1 == k:
        print('root', data, end=' ')
    else:
        print_k_distance_node_convert(left, k - d1 - 2)
        return 1 + d1
    
# Check if right subtree
dr = print_k_distance_node_convert(right, target, k)
if dr != -1:
    if dr + 1 == k:
        print('root', data, end=' ')
    else:
        print_k_distance_node_convert(right, k - dr - 2)
        return 1 + dr
    
return -1

def main():
    # Reading the binary tree
    root = Node(10)
    root.left = Node(8)
    root.right = Node(12)
    root.left = Node(10)