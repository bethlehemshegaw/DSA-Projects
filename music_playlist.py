
class Song:
    def __init__(self, song_id, title, artist, album, duration):
        if not isinstance(song_id, (int, str)) or isinstance(song_id, bool):
            raise ValueError("Song ID must be an integer or a string.")

        if not isinstance(duration, int) or isinstance(duration, bool) or duration <= 0:
            raise ValueError("Duration must be a positive integer (seconds).")

        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

    def __str__(self):
        minutes = self.duration // 60
        seconds = self.duration % 60
        return (
            f"ID: {self.song_id} | {self.title} | {self.artist} | "
            f"{self.album} | {minutes}:{seconds:02d}"
        )


class Node:
    """Node used by singly and circular singly linked lists."""

    def __init__(self, data):
        self.data = data
        self.next = None


class DNode:
    

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class PlaylistBase:
    

    def __init__(self, doubly=False, circular=False):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
        self.doubly = doubly
        self.circular = circular

    def _make_node(self, song):
        if self.doubly:
            return DNode(song)
        return Node(song)

    def _id_exists(self, song_id):
        cur = self.head
        count = 0

        while cur is not None and count < self.size:
            if cur.data.song_id == song_id:
                return True
            cur = cur.next
            count += 1

        return False

    def add_song(self, song):
        """Add a song at the end of the playlist."""
        return self.insert_song(self.size, song)

    def insert_song(self, position, song):
        """Insert a song at a zero-based position."""
        if not isinstance(song, Song):
            print("Invalid song. Please provide a Song object.")
            return False

        if not isinstance(position, int) or isinstance(position, bool):
            print("Invalid position. Position must be an integer.")
            return False

        if position < 0 or position > self.size:
            print("Invalid position. It must be between 0 and", self.size)
            return False

        if self._id_exists(song.song_id):
            print("A song with this ID already exists.")
            return False

        node = self._make_node(song)

        # First node
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
            self.size = 1

            if self.circular:
                self.tail.next = self.head

            return True

        # Insert at the beginning
        if position == 0:
            node.next = self.head

            if self.doubly:
                self.head.prev = node

            self.head = node

        else:
            # Find the node immediately before the required position
            prev = self.head
            index = 0

            while index < position - 1:
                prev = prev.next
                index += 1

            node.next = prev.next
            prev.next = node

            if self.doubly:
                node.prev = prev
                if node.next is not None:
                    node.next.prev = node

        if position == self.size:
            self.tail = node

        self.size += 1

        if self.circular:
            self.tail.next = self.head

        return True

    def remove_song(self, song_id):
        """Remove a song by ID and update the current song if necessary."""
        if self.head is None:
            print("The playlist is empty.")
            return False

        prev = None
        cur = self.head

        while cur is not None and cur.data.song_id != song_id:
            prev = cur
            cur = cur.next

            if self.circular and cur is self.head:
                cur = None
                break

        if cur is None:
            print("Song ID was not found.")
            return False

        target = cur
        was_current = (target is self.current)

        # Save the possible next and previous nodes before changing links.
        successor = target.next
        if self.doubly:
            predecessor = target.prev
        else:
            predecessor = prev

        # Removing the only node
        if self.size == 1:
            self.head = None
            self.tail = None
            self.current = None
            self.size = 0
            return True

        # Remove from the beginning
        if target is self.head:
            self.head = target.next
            if self.doubly:
                self.head.prev = None

        # Remove from the middle or end
        else:
            if self.doubly:
                predecessor.next = target.next
            else:
                prev.next = target.next

            if self.doubly and target.next is not None:
                target.next.prev = predecessor

        # Update tail when the last node is removed.
        if target is self.tail:
            self.tail = predecessor

        self.size -= 1

        if self.circular:
            self.tail.next = self.head
        else:
            self.tail.next = None


        if was_current:
            if self.circular:
                self.current = successor
            elif successor is not None:
                self.current = successor
            else:
                self.current = predecessor

        
        target.next = None
        if self.doubly:
            target.prev = None

        return True

    def search_song(self, title):
        """Return every song whose title matches, ignoring letter case."""
        matches = []
        cur = self.head
        count = 0
        wanted = title.lower()

        while cur is not None and count < self.size:
            if cur.data.title.lower() == wanted:
                matches.append(cur.data)

            cur = cur.next
            count += 1

        return matches

    def current_song(self):
        if self.current is None:
            print("There is no current song.")
            return None
        return self.current.data

    def next_song(self):
        if self.current is None:
            print("The playlist is empty.")
            return None

        if self.circular:
            self.current = self.current.next
            return self.current.data

        if self.current.next is None:
            print("You are already at the end of the playlist.")
            return self.current.data

        self.current = self.current.next
        return self.current.data

    def previous_song(self):
        if not self.doubly:
            print("Previous navigation is available only in a doubly linked playlist.")
            return None

        if self.current is None:
            print("The playlist is empty.")
            return None

        if self.current.prev is None:
            print("You are already at the beginning of the playlist.")
            return self.current.data

        self.current = self.current.prev
        return self.current.data

    def display_playlist(self):
        if self.head is None:
            return "The playlist is empty."

        lines = []
        cur = self.head
        count = 0

        while cur is not None and count < self.size:
            marker = "  <-- current" if cur is self.current else ""
            lines.append(str(cur.data) + marker)
            cur = cur.next
            count += 1

        return "\n".join(lines)

    def total_duration(self):
        total = 0
        cur = self.head
        count = 0

        while cur is not None and count < self.size:
            total += cur.data.duration
            cur = cur.next
            count += 1

        return total

    def reverse_playlist(self):
        """Reverse node links without changing Song objects."""
        if self.size <= 1:
            return True

        old_head = self.head
        old_tail = self.tail

        if self.doubly:
            cur = self.head

            while cur is not None:
                nxt = cur.next
                cur.next = cur.prev
                cur.prev = nxt
                cur = nxt

            self.head = old_tail
            self.tail = old_head

        elif self.circular:
            prev = self.tail
            cur = self.head
            count = 0

            while count < self.size:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
                count += 1

            self.head = old_tail
            self.tail = old_head
            self.tail.next = self.head

        else:
            prev = None
            cur = self.head

            while cur is not None:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt

            self.head = prev
            self.tail = old_head
            self.tail.next = None

        # The current node reference is intentionally not changed.
        return True


class SinglyLinkedPlaylist(PlaylistBase):
    def __init__(self):
        super().__init__(doubly=False, circular=False)


class DoublyLinkedPlaylist(PlaylistBase):
    def __init__(self):
        super().__init__(doubly=True, circular=False)


class CircularSinglyLinkedPlaylist(PlaylistBase):
    def __init__(self):
        super().__init__(doubly=False, circular=True)


def make_demo_songs():
    """Create the three songs used in the assignment demonstration."""
    song_a = Song(1, "Song A", "Artist A", "Album A", 180)
    song_b = Song(2, "Song B", "Artist B", "Album B", 240)
    song_c = Song(3, "Song C", "Artist C", "Album C", 200)
    return song_a, song_b, song_c


def run_demo():
    song_a, song_b, song_c = make_demo_songs()

    print("\n========== SINGLY LINKED PLAYLIST ==========")
    singly = SinglyLinkedPlaylist()
    singly.add_song(song_a)
    singly.add_song(song_b)
    singly.add_song(song_c)

    print(singly.display_playlist())
    print("Total duration:", singly.total_duration(), "seconds")

    singly.next_song()
    singly.next_song()
    print("Current song:", singly.current_song().title)
    singly.next_song()  

    print("\n========== DOUBLY LINKED PLAYLIST ==========")
    doubly = DoublyLinkedPlaylist()
    doubly.add_song(song_a)
    doubly.add_song(song_b)
    doubly.add_song(song_c)

    doubly.next_song()  
    doubly.next_song()  
    doubly.previous_song()  
    print("After next and previous navigation:")
    print("Current song:", doubly.current_song().title)

    doubly.remove_song(2)  
    print("After deleting Song B:")
    print(doubly.display_playlist())
    print("Total duration:", doubly.total_duration(), "seconds")

    doubly.reverse_playlist()
    print("After reversing:")
    print(doubly.display_playlist())
    print("Current song remains:", doubly.current_song().title)

    print("\n========== CIRCULAR SINGLY LINKED PLAYLIST ==========")
    circular = CircularSinglyLinkedPlaylist()
    circular.add_song(song_a)
    circular.add_song(song_b)
    circular.add_song(song_c)

    circular.next_song()
    circular.next_song()
    print("Current song:", circular.current_song().title)
    circular.next_song()  
    print("After moving next from the last song:", circular.current_song().title)
    print(circular.display_playlist())


def run_tests():
    """Basic tests for operations and important edge cases."""
    a, b, c = make_demo_songs()

    # Singly linked list: insertion, navigation, deletion and reversal.
    singly = SinglyLinkedPlaylist()
    assert singly.add_song(a)
    assert singly.add_song(b)
    assert singly.add_song(c)
    assert singly.size == 3
    assert singly.total_duration() == 620
    assert singly.current_song() is a

    assert not singly.add_song(Song(1, "Different title", "X", "Y", 100))
    assert not singly.insert_song(5, Song(4, "Invalid position", "X", "Y", 100))

    matches = singly.search_song("song a")
    assert len(matches) == 1 and matches[0] is a

    singly.next_song()
    singly.next_song()
    assert singly.current_song() is c
    singly.next_song()
    assert singly.current_song() is c  

    singly.reverse_playlist()
    assert singly.head.data is c
    assert singly.tail.data is a
    assert singly.current_song() is c  

    # Select the tail, then delete it. The predecessor becomes current.
    singly.next_song()
    singly.next_song()
    assert singly.current_song() is a
    assert singly.remove_song(1)
    assert singly.current_song() is b
    assert singly.tail.data is b

    # Doubly linked list: previous navigation and correct links.
    doubly = DoublyLinkedPlaylist()
    doubly.add_song(a)
    doubly.add_song(b)
    doubly.add_song(c)
    doubly.next_song()
    doubly.next_song()
    assert doubly.current_song() is c
    doubly.previous_song()
    assert doubly.current_song() is b

    assert doubly.remove_song(2)
    assert doubly.current_song() is c
    assert doubly.head.data is a
    assert doubly.tail.data is c
    assert doubly.head.next.prev is doubly.head
    assert doubly.tail.prev is doubly.head
    assert doubly.total_duration() == 380

    doubly.reverse_playlist()
    assert doubly.head.data is c
    assert doubly.tail.data is a
    assert doubly.current_song() is c
    assert doubly.head.next.prev is doubly.head

    # Circular list: wraps around, traverses exactly size nodes, and deletes.
    circular = CircularSinglyLinkedPlaylist()
    circular.add_song(a)
    circular.add_song(b)
    circular.add_song(c)
    assert circular.tail.next is circular.head

    circular.next_song()
    circular.next_song()
    assert circular.current_song() is c
    circular.next_song()
    assert circular.current_song() is a

    circular.reverse_playlist()
    assert circular.head.data is c
    assert circular.tail.data is a
    assert circular.tail.next is circular.head

    assert circular.remove_song(2)
    assert circular.size == 2
    assert circular.tail.next is circular.head
    assert circular.total_duration() == 380

    # Empty and one-node cases.
    empty = SinglyLinkedPlaylist()
    assert empty.current_song() is None
    assert empty.remove_song(99) is False
    assert empty.total_duration() == 0
    assert empty.reverse_playlist()

    one = CircularSinglyLinkedPlaylist()
    assert one.add_song(a)
    assert one.head is one.tail
    assert one.tail.next is one.head
    assert one.remove_song(1)
    assert one.head is None and one.tail is None and one.current is None

    # Invalid duration is rejected.
    try:
        Song(10, "Bad", "Artist", "Album", 0)
        assert False, "A zero duration should be rejected."
    except ValueError:
        pass

    print("All tests passed.")


if __name__ == "__main__":
    run_tests()
    run_demo()
