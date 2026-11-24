class BTreeNode:
    def __init__(self, leaf=False):
        self.keys = []
        self.children = []
        self.leaf = leaf
        
class BTree:
    def __init__(self, t):
        self.root = BTreeNode(True)
        self.t = t

    def search(self, node, k):
        i = 0

        while i < len(node.keys) and k > node.keys[i]:
            i += 1

        if i < len(node.keys) and k == node.keys[i]:
            return node, i

        if node.leaf:
            return None

        return self.search(node.children[i], k)


    def split_child(self, parent, i):
        t = self.t
        y = parent.children[i]
        z = BTreeNode(y.leaf)

        parent.keys.insert(i, y.keys[t-1])
        parent.children.insert(i+1, z)

        z.keys = y.keys[t:]
        y.keys = y.keys[:t-1]

        if not y.leaf:
            z.children = y.children[t:]
            y.children = y.children[:t]


    def insert(self, k):
        root = self.root

        if len(root.keys) == 2*self.t-1:
            s = BTreeNode(False)
            self.root = s

            s.children.append(root)
            self.split_child(s, 0)
            self.insert_nonfull(s, k)

        else:
            self.insert_nonfull(root, k)


    def insert_nonfull(self, node, k):
        i = len(node.keys)-1

        if node.leaf:
            node.keys.append(None)

            while i >= 0 and k < node.keys[i]:
                node.keys[i+1] = node.keys[i]
                i -= 1

            node.keys[i+1] = k

        else:
            while i >= 0 and k < node.keys[i]:
                i -= 1

            i += 1

            if len(node.children[i].keys) == 2*self.t-1:
                self.split_child(node, i)

                if k > node.keys[i]:
                    i += 1

            self.insert_nonfull(node.children[i], k)