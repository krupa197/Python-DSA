"""
LRU CACHE & DESIGN - EXERCISES
==============================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Every problem here is a "design a data structure" question. Before coding,
write down (as comments):
    1. every operation and its target complexity
    2. which structure gives each operation that complexity
       (dict = find by key, linked list / OrderedDict = order,
        list = random / by index, heap = min / max, bisect = sorted search)
    3. what each structure stores, and how you keep them IN SYNC

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. LRU cache using collections.OrderedDict.
#    get(key) -> value or -1; put(key, value). Both O(1).
#    When full, put evicts the LEAST recently used key (get and put both "use").
#    Hint 1: move_to_end(key) marks a key as newest.
#    Hint 2: popitem(last=False) removes the oldest.
class OrderedLRU:
    def __init__(self, capacity):
        pass

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError


# 2. Browser history. BrowserHistory(homepage); visit(url) clears all forward
#    history; back(steps) / forward(steps) move as far as possible and return
#    the current url.
#    Hint 1: a list of pages + an index of the current page.
#    Hint 2: visit: cut the list after the current index, then append.
class BrowserHistory:
    def __init__(self, homepage):
        pass

    def visit(self, url):
        raise NotImplementedError

    def back(self, steps):
        raise NotImplementedError

    def forward(self, steps):
        raise NotImplementedError


# 3. Rate limiter: should_print(timestamp, message) -> True if this message
#    was NOT printed in the last 10 seconds (allowed again at last + 10).
#    Timestamps never decrease.
#    Hint 1: a dict message -> next allowed time.
class Logger:
    def __init__(self):
        pass

    def should_print(self, timestamp, message):
        raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. LRU cache FROM SCRATCH: no OrderedDict! get / put in O(1).
#    Hint 1: dict key -> node, and a doubly linked list keeps the use order.
#    Hint 2: two sentinel nodes (head, tail) remove every special case.
#            Nodes must store their key, so eviction can delete it from the dict.
class LRUCache:
    def __init__(self, capacity):
        pass

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError


# 5. insert(x) / remove(x) -> bool (did it change?), get_random() -> a random
#    element (each equally likely). ALL in average O(1).
#    Hint 1: a list for random access, a dict value -> its index in the list.
#    Hint 2: to remove from the middle, move the LAST element into the hole.
class RandomizedSet:
    def __init__(self):
        pass

    def insert(self, x):
        raise NotImplementedError

    def remove(self, x):
        raise NotImplementedError

    def get_random(self):
        raise NotImplementedError


# 6. First unique number in a stream. FirstUnique(nums); add(value);
#    show_first_unique() -> the oldest value seen exactly once, or -1.
#    Target: O(1) per operation.
#    Hint 1: count every value in a dict.
#    Hint 2: keep the unique values in insertion order (an OrderedDict used as
#            an ordered set); drop a value the moment it becomes a duplicate.
class FirstUnique:
    def __init__(self, nums):
        pass

    def show_first_unique(self):
        raise NotImplementedError

    def add(self, value):
        raise NotImplementedError


# 7. Time-based key-value store. set(key, value, timestamp);
#    get(key, timestamp) -> the value with the largest timestamp <= timestamp,
#    or "" if none. Timestamps for each key are set in increasing order.
#    Target: get in O(log n).
#    Hint 1: dict key -> list of (timestamp, value), already sorted.
#    Hint 2: bisect to find the last timestamp <= the query.
class TimeMap:
    def __init__(self):
        pass

    def set(self, key, value, timestamp):
        raise NotImplementedError

    def get(self, key, timestamp):
        raise NotImplementedError


# 8. Calendar without double booking. book(start, end) books [start, end)
#    and returns True, or returns False (and books nothing) if it overlaps an
#    existing booking. [10, 20) and [20, 30) do NOT overlap.
#    Target: O(log n) search (inserting into a list is O(n), that's fine).
#    Hint 1: keep the bookings sorted by start.
#    Hint 2: bisect finds the neighbours; only the one just before and the one
#            just after can overlap.
class MyCalendar:
    def __init__(self):
        pass

    def book(self, start, end):
        raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. LFU cache: evict the key used the FEWEST times; ties -> least recently
#    used. get / put in O(1). capacity can be 0.
#    Hint 1: dict key -> value, dict key -> frequency.
#    Hint 2: dict frequency -> OrderedDict of keys (LRU order within that
#            frequency) and a min_freq variable. A new key resets min_freq to 1.
class LFUCache:
    def __init__(self, capacity):
        pass

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError


# 10. All O(1): inc(key) adds 1 (new keys start at 1), dec(key) subtracts 1
#     (a key reaching 0 is removed; dec is only called on existing keys),
#     get_max_key() / get_min_key() return ANY key with the max / min count,
#     or "" if empty.
#     Hint 1: a heap would be O(log n). Counts only change by 1 at a time...
#     Hint 2: a doubly linked list of BUCKETS sorted by count, each bucket a set
#             of keys; dict key -> its bucket. A key moves to the neighbour
#             bucket (create it if missing, delete buckets that become empty).
class AllOne:
    def __init__(self):
        pass

    def inc(self, key):
        raise NotImplementedError

    def dec(self, key):
        raise NotImplementedError

    def get_max_key(self):
        raise NotImplementedError

    def get_min_key(self):
        raise NotImplementedError


# 11. Randomized collection WITH duplicates. insert(x) -> True if x was not
#     present before; remove(x) removes ONE copy, True if x was present;
#     get_random() -> each stored copy equally likely. Average O(1).
#     Hint 1: like problem 5, but the dict maps value -> SET of indexes.
#     Hint 2: careful when the last element is the one you remove.
class RandomizedCollection:
    def __init__(self):
        pass

    def insert(self, x):
        raise NotImplementedError

    def remove(self, x):
        raise NotImplementedError

    def get_random(self):
        raise NotImplementedError


# 12. Mini Twitter. post_tweet(user, tweet_id); follow(a, b); unfollow(a, b);
#     get_news_feed(user) -> the 10 most recent tweet ids posted by the user or
#     anyone they follow, newest first. A user always sees their own tweets.
#     Hint 1: a global clock: store (time, tweet_id) per user.
#     Hint 2: only the 10 newest tweets of each followed user can matter; merge
#             them with heapq.nlargest (or a heap of list heads).
class Twitter:
    def __init__(self):
        pass

    def post_tweet(self, user, tweet_id):
        raise NotImplementedError

    def follow(self, follower, followee):
        raise NotImplementedError

    def unfollow(self, follower, followee):
        raise NotImplementedError

    def get_news_feed(self, user):
        raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _lru_basic(cls):
    c = cls(2)
    c.put(1, 1)
    c.put(2, 2)
    out = [c.get(1)]
    c.put(3, 3)                       # evicts 2
    out.append(c.get(2))
    c.put(4, 4)                       # evicts 1
    out += [c.get(1), c.get(3), c.get(4)]
    return out


def _lru_update(cls):
    c = cls(2)
    c.put(2, 1)
    c.put(2, 2)                       # update, not a new key
    out = [c.get(2)]
    c.put(1, 1)
    c.put(4, 1)                       # evicts 2 (least recently used)
    out += [c.get(2), c.get(1), c.get(4)]
    one = cls(1)
    one.put(1, 1)
    one.put(2, 2)
    out += [one.get(1), one.get(2)]
    return out


def _browser(cls):
    b = cls("leetcode.com")
    b.visit("google.com")
    b.visit("facebook.com")
    b.visit("youtube.com")
    out = [b.back(1), b.back(1), b.forward(1)]
    b.visit("linkedin.com")
    out += [b.forward(2), b.back(2), b.back(7)]
    return out


def _logger(cls):
    lg = cls()
    calls = [(1, "foo"), (2, "bar"), (3, "foo"), (8, "bar"), (10, "foo"), (11, "foo")]
    return [lg.should_print(t, m) for t, m in calls]


def _rset(cls):
    s = cls()
    out = [s.insert(1), s.remove(2), s.insert(2), s.get_random() in (1, 2),
           s.remove(1), s.insert(2), s.get_random()]
    return out


def _rset_stress(cls):
    s = cls()
    for x in range(100):
        s.insert(x)
    for x in range(0, 100, 2):
        s.remove(x)
    ok = all(s.get_random() % 2 == 1 for _ in range(200))
    ok = ok and all(s.remove(x) for x in range(1, 100, 2))
    return ok and not s.remove(1)


def _first_unique(cls):
    a = cls([2, 3, 5])
    out = [a.show_first_unique()]
    a.add(5)
    out.append(a.show_first_unique())
    a.add(2)
    out.append(a.show_first_unique())
    a.add(3)
    out.append(a.show_first_unique())
    b = cls([7, 7, 7])
    out.append(b.show_first_unique())
    b.add(3)
    out.append(b.show_first_unique())
    b.add(3)
    out.append(b.show_first_unique())
    b.add(17)
    out.append(b.show_first_unique())
    return out


def _timemap(cls):
    t = cls()
    t.set("foo", "bar", 1)
    out = [t.get("foo", 1), t.get("foo", 3)]
    t.set("foo", "bar2", 4)
    out += [t.get("foo", 4), t.get("foo", 5), t.get("foo", 0), t.get("x", 1)]
    return out


def _calendar(cls):
    c = cls()
    return [c.book(s, e) for s, e in [(10, 20), (15, 25), (20, 30), (5, 10), (5, 15), (25, 26)]]


def _lfu(cls):
    c = cls(2)
    c.put(1, 1)
    c.put(2, 2)
    out = [c.get(1)]
    c.put(3, 3)                       # evicts 2 (frequency 1)
    out += [c.get(2), c.get(3)]
    c.put(4, 4)                       # 1 and 3 both used twice: evict LRU = 1
    out += [c.get(1), c.get(3), c.get(4)]
    zero = cls(0)
    zero.put(0, 0)
    out.append(zero.get(0))
    return out


def _all_one(cls):
    a = cls()
    a.inc("hello")
    a.inc("hello")
    out = [a.get_max_key(), a.get_min_key()]
    a.inc("leet")
    out += [a.get_max_key(), a.get_min_key()]
    a.dec("hello")
    a.dec("hello")
    out += [a.get_max_key(), a.get_min_key()]
    a.dec("leet")
    out += [a.get_max_key(), a.get_min_key()]
    return out


def _rcoll(cls):
    c = cls()
    out = [c.insert(1), c.insert(1), c.insert(2), c.get_random() in (1, 2),
           c.remove(1), c.get_random() in (1, 2), c.remove(1), c.remove(1), c.get_random()]
    return out


def _twitter(cls):
    t = cls()
    t.post_tweet(1, 5)
    out = [t.get_news_feed(1)]
    t.follow(1, 2)
    t.post_tweet(2, 6)
    out.append(t.get_news_feed(1))
    t.unfollow(1, 2)
    out.append(t.get_news_feed(1))
    t.unfollow(1, 1)                  # must not hide your own tweets
    out.append(t.get_news_feed(1))
    return out


def _twitter_many(cls):
    t = cls()
    for i in range(8):
        t.post_tweet(1, i)
        t.post_tweet(2, 100 + i)
    t.follow(3, 1)
    t.follow(3, 2)
    return t.get_news_feed(3)


TESTS = {
    "OrderedLRU": [
        ("basic eviction", _lru_basic, [1, -1, -1, 3, 4]),
        ("update / capacity 1", _lru_update, [2, -1, 1, 1, -1, 2]),
    ],
    "BrowserHistory": [
        ("LeetCode example", _browser,
         ["facebook.com", "google.com", "facebook.com", "linkedin.com", "google.com", "leetcode.com"]),
    ],
    "Logger": [
        ("foo / bar", _logger, [True, True, False, False, False, True]),
    ],
    "LRUCache": [
        ("basic eviction", _lru_basic, [1, -1, -1, 3, 4]),
        ("update / capacity 1", _lru_update, [2, -1, 1, 1, -1, 2]),
    ],
    "RandomizedSet": [
        ("insert / remove / random", _rset, [True, False, True, True, True, False, 2]),
        ("100 inserts, 50 removes", _rset_stress, True),
    ],
    "FirstUnique": [
        ("two streams", _first_unique, [2, 2, 3, -1, -1, 3, -1, 17]),
    ],
    "TimeMap": [
        ("foo / bar", _timemap, ["bar", "bar", "bar2", "bar2", "", ""]),
    ],
    "MyCalendar": [
        ("bookings", _calendar, [True, False, True, True, False, False]),
    ],
    "LFUCache": [
        ("LeetCode example + capacity 0", _lfu, [1, -1, 3, -1, 3, 4, -1]),
    ],
    "AllOne": [
        ("inc / dec / max / min", _all_one, ["hello", "hello", "hello", "leet", "leet", "leet", "", ""]),
    ],
    "RandomizedCollection": [
        ("duplicates", _rcoll, [True, False, True, True, True, True, True, False, 2]),
    ],
    "Twitter": [
        ("follow / unfollow", _twitter, [[5], [6, 5], [5], [5]]),
        ("only the 10 newest", _twitter_many,
         [107, 7, 106, 6, 105, 5, 104, 4, 103, 3]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())