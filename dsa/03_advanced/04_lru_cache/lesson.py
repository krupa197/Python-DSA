"""
DSA LEVEL 3 - TOPIC 4: LRU CACHE (and other "design" data structures)
=====================================================================
Run:  python lesson.py

Prerequisite: 03_hash_tables, 04_linked_lists (doubly linked list + sentinels).

Contents
  1. What a cache is, and the LRU eviction rule
  2. Why one structure is not enough
  3. LRU from scratch: hash map + doubly linked list
  4. LRU with collections.OrderedDict
  5. Pattern: LFU cache (least FREQUENTLY used)
  6. Pattern: O(1) insert / delete / get_random
  7. How to approach any "design a data structure" question
"""
import random
from collections import OrderedDict, defaultdict

# =================================================================
# 1. WHAT A CACHE IS
# =================================================================
# A cache keeps a LIMITED number of results so they can be reused quickly.
# When it is full and a new key arrives, something must be EVICTED.
# LRU = Least Recently Used: throw away the key that was used longest ago.
#
#   capacity 2:  put(1) put(2) get(1) put(3)
#   order (old -> new):  [1] [1,2] [2,1] -> full, evict 2 -> [1,3]
#
# Required: get(key) and put(key, value) both in O(1).

# =================================================================
# 2. WHY ONE STRUCTURE IS NOT ENOUGH
# =================================================================
#   dict alone          -> O(1) lookup, but which key is the oldest? O(n) scan
#   list as an order    -> oldest is at the front, but moving a key = O(n)
#   doubly linked list  -> O(1) move/remove IF you already hold the node
#   dict key -> NODE    -> gives you the node in O(1)
# Together: the dict finds the node, the list keeps the order. Both O(1).
#
#   head <-> [oldest] <-> ... <-> [newest] <-> tail      (head/tail = sentinels)


# =================================================================
# 3. LRU FROM SCRATCH
# =================================================================
class Node:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key=None, val=None):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.map = {}                         # key -> Node
        self.head, self.tail = Node(), Node() # sentinels: no empty-list special cases
        self.head.next, self.tail.prev = self.tail, self.head

    def _unlink(self, node):                  # O(1)
        node.prev.next, node.next.prev = node.next, node.prev

    def _append(self, node):                  # O(1), newest goes before tail
        node.prev, node.next = self.tail.prev, self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key):
        node = self.map.get(key)
        if node is None:
            return -1
        self._unlink(node)                    # used now -> becomes the newest
        self._append(node)
        return node.val

    def put(self, key, val):
        if key in self.map:                   # update + mark as newest
            node = self.map[key]
            node.val = val
            self._unlink(node)
            self._append(node)
            return
        if len(self.map) == self.cap:         # evict the oldest (right after head)
            oldest = self.head.next
            self._unlink(oldest)
            del self.map[oldest.key]          # this is why nodes store their key!
        node = Node(key, val)
        self.map[key] = node
        self._append(node)

    def order(self):                          # for printing: oldest -> newest
        out, cur = [], self.head.next
        while cur is not self.tail:
            out.append(cur.key)
            cur = cur.next
        return out


print("=== 3. LRU from scratch ===")
c = LRUCache(2)
c.put(1, "a"); c.put(2, "b")
print("get(1) =", c.get(1), "| order:", c.order())
c.put(3, "c")                                 # evicts 2
print("after put(3): order:", c.order(), "| get(2) =", c.get(2))


# =================================================================
# 4. LRU WITH OrderedDict
# =================================================================
# OrderedDict IS a hash map + doubly linked list inside. In real code use
# this; in interviews, be ready to build version 3 too.
class LRUCacheOD:
    def __init__(self, capacity):
        self.cap = capacity
        self.d = OrderedDict()

    def get(self, key):
        if key not in self.d:
            return -1
        self.d.move_to_end(key)               # mark as newest
        return self.d[key]

    def put(self, key, val):
        self.d[key] = val
        self.d.move_to_end(key)
        if len(self.d) > self.cap:
            self.d.popitem(last=False)        # pop the oldest


print("\n=== 4. OrderedDict version ===")
c2 = LRUCacheOD(2)
c2.put(1, 1); c2.put(2, 2); c2.get(1); c2.put(3, 3)
print("keys oldest -> newest:", list(c2.d))


# =================================================================
# 5. LFU CACHE
# =================================================================
# Evict the key used the FEWEST times; ties -> the least recently used.
# Groups: freq -> OrderedDict of keys (its own LRU order), plus min_freq.
# A get moves the key from group f to group f+1. All O(1).
class LFUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.val, self.freq = {}, {}
        self.groups = defaultdict(OrderedDict)
        self.min_freq = 0

    def _touch(self, key):
        f = self.freq[key]
        del self.groups[f][key]
        if not self.groups[f] and self.min_freq == f:
            self.min_freq = f + 1
        self.freq[key] = f + 1
        self.groups[f + 1][key] = None

    def get(self, key):
        if key not in self.val:
            return -1
        self._touch(key)
        return self.val[key]

    def put(self, key, value):
        if self.cap == 0:
            return
        if key in self.val:
            self.val[key] = value
            self._touch(key)
            return
        if len(self.val) == self.cap:
            old, _ = self.groups[self.min_freq].popitem(last=False)
            del self.val[old], self.freq[old]
        self.val[key], self.freq[key] = value, 1
        self.groups[1][key] = None
        self.min_freq = 1                     # a new key always has frequency 1


print("\n=== 5. LFU ===")
lfu = LFUCache(2)
lfu.put(1, 1); lfu.put(2, 2); lfu.get(1)      # 1 used twice, 2 once
lfu.put(3, 3)                                 # evicts 2 (lowest frequency)
print("get(2) =", lfu.get(2), "| get(1) =", lfu.get(1), "| get(3) =", lfu.get(3))


# =================================================================
# 6. O(1) INSERT / DELETE / GET_RANDOM
# =================================================================
# A list gives O(1) random choice; a dict value -> index gives O(1) lookup.
# Delete in O(1): move the LAST element into the hole, then pop the end.
class RandomizedSet:
    def __init__(self):
        self.items, self.index = [], {}

    def insert(self, x):
        if x in self.index:
            return False
        self.index[x] = len(self.items)
        self.items.append(x)
        return True

    def remove(self, x):
        if x not in self.index:
            return False
        i, last = self.index[x], self.items[-1]
        self.items[i], self.index[last] = last, i     # fill the hole with the last item
        self.items.pop()
        del self.index[x]
        return True

    def get_random(self):
        return random.choice(self.items)


print("\n=== 6. RandomizedSet ===")
rs = RandomizedSet()
for x in [10, 20, 30]:
    rs.insert(x)
rs.remove(10)
print("items:", rs.items, "| index:", rs.index, "| random pick in set:", rs.get_random() in rs.index)


# =================================================================
# 7. HOW TO APPROACH "DESIGN A DATA STRUCTURE"
# =================================================================
#  1. List every operation and its REQUIRED complexity.
#  2. For each operation ask: which structure does it in that time?
#       find by key -> dict      order / oldest / newest -> linked list or deque
#       min / max   -> heap      random element         -> list
#       sorted order / k-th -> BST, bisect, Fenwick (03_fenwick_trees)
#  3. Combine them, and decide what each one stores (dict -> node, node -> key).
#  4. Walk through every operation and check ALL structures stay in sync.
#  5. Test the edge cases: capacity 0 or 1, updating an existing key,
#     removing the last element.
print("\nDone. Now open exercises.py!")