"""
LRU CACHE & DESIGN - SOLUTIONS (look only after trying exercises.py!)
=====================================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
import bisect
import heapq
import random
from collections import OrderedDict, defaultdict

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. LRU with OrderedDict - O(1). The dict order IS the use order.
class OrderedLRU:
    def __init__(self, capacity):
        self.cap = capacity
        self.d = OrderedDict()

    def get(self, key):
        if key not in self.d:
            return -1
        self.d.move_to_end(key)
        return self.d[key]

    def put(self, key, value):
        self.d[key] = value
        self.d.move_to_end(key)
        if len(self.d) > self.cap:
            self.d.popitem(last=False)


# 2. Browser history - a list of pages and the index of the current page.
#    visit() drops everything after the current page (the forward history).
class BrowserHistory:
    def __init__(self, homepage):
        self.pages = [homepage]
        self.cur = 0

    def visit(self, url):
        del self.pages[self.cur + 1:]
        self.pages.append(url)
        self.cur += 1

    def back(self, steps):
        self.cur = max(0, self.cur - steps)
        return self.pages[self.cur]

    def forward(self, steps):
        self.cur = min(len(self.pages) - 1, self.cur + steps)
        return self.pages[self.cur]


# 3. Logger - message -> the earliest time it may be printed again.
class Logger:
    def __init__(self):
        self.next_ok = {}

    def should_print(self, timestamp, message):
        if timestamp < self.next_ok.get(message, 0):
            return False
        self.next_ok[message] = timestamp + 10
        return True


# ---------------- CORE ----------------

# 4. LRU from scratch - dict key -> node + doubly linked list with sentinels.
#    head.next is the least recently used, tail.prev the most recent.
class _Node:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key=None, val=None):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.map = {}
        self.head, self.tail = _Node(), _Node()
        self.head.next, self.tail.prev = self.tail, self.head

    def _unlink(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _append(self, node):
        node.prev, node.next = self.tail.prev, self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key):
        node = self.map.get(key)
        if node is None:
            return -1
        self._unlink(node)
        self._append(node)
        return node.val

    def put(self, key, value):
        if key in self.map:
            node = self.map[key]
            node.val = value
            self._unlink(node)
            self._append(node)
            return
        if len(self.map) == self.cap:
            oldest = self.head.next
            self._unlink(oldest)
            del self.map[oldest.key]       # the node knows its key: O(1) delete
        node = _Node(key, value)
        self.map[key] = node
        self._append(node)


# 5. RandomizedSet - list for random access + dict value -> index.
#    Removing from the middle: move the last item into the hole, pop the end.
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
        self.items[i] = last
        self.index[last] = i
        self.items.pop()
        del self.index[x]                  # after updating last (x may BE last)
        return True

    def get_random(self):
        return random.choice(self.items)


# 6. First unique - counts + an OrderedDict of the values seen exactly once.
#    Its first key is always the answer. Everything is O(1).
class FirstUnique:
    def __init__(self, nums):
        self.count = defaultdict(int)
        self.unique = OrderedDict()
        for x in nums:
            self.add(x)

    def show_first_unique(self):
        return next(iter(self.unique)) if self.unique else -1

    def add(self, value):
        self.count[value] += 1
        if self.count[value] == 1:
            self.unique[value] = None
        elif self.count[value] == 2:
            del self.unique[value]


# 7. TimeMap - per key, parallel sorted lists of timestamps and values.
#    get: bisect_right finds the first timestamp > t; the one before it wins.
class TimeMap:
    def __init__(self):
        self.times = defaultdict(list)
        self.values = defaultdict(list)

    def set(self, key, value, timestamp):
        self.times[key].append(timestamp)  # timestamps arrive in increasing order
        self.values[key].append(value)

    def get(self, key, timestamp):
        i = bisect.bisect_right(self.times.get(key, []), timestamp)
        return self.values[key][i - 1] if i else ""


# 8. Calendar - bookings sorted by start. A new booking can only collide with
#    its two neighbours in that order.
class MyCalendar:
    def __init__(self):
        self.bookings = []

    def book(self, start, end):
        i = bisect.bisect_left(self.bookings, (start, end))
        if i > 0 and self.bookings[i - 1][1] > start:
            return False
        if i < len(self.bookings) and self.bookings[i][0] < end:
            return False
        self.bookings.insert(i, (start, end))
        return True


# ---------------- CHALLENGE ----------------

# 9. LFU - freq -> OrderedDict of keys (LRU order inside each frequency).
#    min_freq tracks the group to evict from. All O(1).
class LFUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.val, self.freq = {}, {}
        self.groups = defaultdict(OrderedDict)
        self.min_freq = 0

    def _touch(self, key):
        f = self.freq[key]
        del self.groups[f][key]
        if not self.groups[f]:
            del self.groups[f]
            if self.min_freq == f:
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
            if not self.groups[self.min_freq]:
                del self.groups[self.min_freq]
            del self.val[old], self.freq[old]
        self.val[key], self.freq[key] = value, 1
        self.groups[1][key] = None
        self.min_freq = 1


# 10. AllOne - a doubly linked list of buckets sorted by count; each bucket
#     holds the set of keys with that count. A count changes by exactly 1, so
#     a key only ever moves to a NEIGHBOUR bucket: O(1).
class _Bucket:
    __slots__ = ("count", "keys", "prev", "next")

    def __init__(self, count):
        self.count = count
        self.keys = set()
        self.prev = self.next = None


class AllOne:
    def __init__(self):
        self.head, self.tail = _Bucket(0), _Bucket(0)   # sentinels
        self.head.next, self.tail.prev = self.tail, self.head
        self.where = {}                                 # key -> bucket

    def _insert_after(self, b, count):
        nb = _Bucket(count)
        nb.prev, nb.next = b, b.next
        b.next.prev = nb
        b.next = nb
        return nb

    def _remove_if_empty(self, b):
        if not b.keys:
            b.prev.next, b.next.prev = b.next, b.prev

    def inc(self, key):
        b = self.where.get(key, self.head)
        nxt = b.next
        if nxt is self.tail or nxt.count != b.count + 1:
            nxt = self._insert_after(b, b.count + 1)
        nxt.keys.add(key)
        self.where[key] = nxt
        if b is not self.head:
            b.keys.discard(key)
            self._remove_if_empty(b)

    def dec(self, key):
        b = self.where[key]
        if b.count == 1:
            del self.where[key]
        else:
            prv = b.prev
            if prv is self.head or prv.count != b.count - 1:
                prv = self._insert_after(prv, b.count - 1)
            prv.keys.add(key)
            self.where[key] = prv
        b.keys.discard(key)
        self._remove_if_empty(b)

    def get_max_key(self):
        b = self.tail.prev
        return "" if b is self.head else next(iter(b.keys))

    def get_min_key(self):
        b = self.head.next
        return "" if b is self.tail else next(iter(b.keys))


# 11. RandomizedCollection - like RandomizedSet, but value -> SET of indexes.
#     Moving the last element: add its new index FIRST, then remove the old
#     one, so the case "the removed copy was the last element" works too.
class RandomizedCollection:
    def __init__(self):
        self.items = []
        self.pos = defaultdict(set)

    def insert(self, x):
        new = not self.pos[x]
        self.pos[x].add(len(self.items))
        self.items.append(x)
        return new

    def remove(self, x):
        if not self.pos.get(x):
            return False
        i = self.pos[x].pop()
        last = self.items[-1]
        self.items[i] = last
        self.pos[last].add(i)
        self.pos[last].discard(len(self.items) - 1)
        self.items.pop()
        if not self.pos[x]:
            del self.pos[x]
        return True

    def get_random(self):
        return random.choice(self.items)


# 12. Twitter - a global clock orders all tweets. Only each user's 10 newest
#     tweets can reach a feed, so merge those with heapq.nlargest.
class Twitter:
    def __init__(self):
        self.clock = 0
        self.tweets = defaultdict(list)       # user -> [(time, tweet_id), ...]
        self.following = defaultdict(set)

    def post_tweet(self, user, tweet_id):
        self.clock += 1
        self.tweets[user].append((self.clock, tweet_id))

    def follow(self, follower, followee):
        if follower != followee:
            self.following[follower].add(followee)

    def unfollow(self, follower, followee):
        self.following[follower].discard(followee)

    def get_news_feed(self, user):
        people = self.following[user] | {user}
        candidates = [t for p in people for t in self.tweets[p][-10:]]
        return [tid for _, tid in heapq.nlargest(10, candidates)]


if __name__ == "__main__":
    run_tests(TESTS, globals())