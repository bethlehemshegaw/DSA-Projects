

from music_playlist import (
    Song,
    SinglyLinkedPlaylist,
    DoublyLinkedPlaylist,
    CircularSinglyLinkedPlaylist,
)


def make_songs():
    song_a = Song(1, "Song A", "Artist A", "Album A", 180)
    song_b = Song(2, "Song B", "Artist B", "Album B", 240)
    song_c = Song(3, "Song C", "Artist C", "Album C", 200)
    song_a_duplicate_title = Song(4, "Song A", "Another Artist", "Other Album", 100)
    return song_a, song_b, song_c, song_a_duplicate_title


def test_singly_playlist():
    a, b, c, same_title = make_songs()
    playlist = SinglyLinkedPlaylist()

    # Empty playlist
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None
    assert playlist.total_duration() == 0
    assert playlist.remove_song(99) is False
    assert playlist.reverse_playlist() is True

    # Append and initial current selection
    assert playlist.add_song(a)
    assert playlist.add_song(b)
    assert playlist.add_song(c)
    assert playlist.current_song() is a
    assert playlist.size == 3
    assert playlist.total_duration() == 620
    assert playlist.tail.next is None

    # Duplicate ID rejected without changing the playlist
    duplicate_id = Song(1, "Other Song", "Artist", "Album", 90)
    assert playlist.add_song(duplicate_id) is False
    assert playlist.size == 3

    # Insert at head, middle and tail
    assert playlist.insert_song(0, same_title)
    assert playlist.head.data is same_title
    assert playlist.insert_song(2, Song(5, "Middle", "Artist", "Album", 60))
    assert playlist.insert_song(playlist.size, Song(6, "Last", "Artist", "Album", 70))
    assert playlist.tail.data.song_id == 6

    # Invalid positions
    before_size = playlist.size
    assert playlist.insert_song(-1, Song(7, "Bad", "Artist", "Album", 50)) is False
    assert playlist.insert_song(playlist.size + 1, Song(8, "Bad", "Artist", "Album", 50)) is False
    assert playlist.size == before_size

    # Search returns all matching titles, case-insensitively
    found = playlist.search_song("sOnG a")
    assert len(found) == 2
    assert found[0] is same_title
    assert found[1] is a

    # Navigation and linear boundary
    playlist.current = playlist.tail
    last_node = playlist.current
    assert playlist.next_song() is last_node.data
    assert playlist.current is last_node

    # Delete head
    assert playlist.remove_song(4)
    assert playlist.head.data.song_id == 1

    # Delete a middle node
    assert playlist.remove_song(5)
    assert playlist.size == 4

    # Delete current tail: select predecessor
    playlist.current = playlist.tail
    old_tail = playlist.tail
    predecessor = playlist.tail
    cur = playlist.head
    while cur.next is not old_tail:
        cur = cur.next
    predecessor = cur
    assert playlist.remove_song(old_tail.data.song_id)
    assert playlist.current is predecessor
    assert playlist.tail is predecessor
    assert playlist.tail.next is None

    # Reverse preserves current node and swaps ends
    current_before_reverse = playlist.current
    old_head = playlist.head
    old_tail = playlist.tail
    assert playlist.reverse_playlist()
    assert playlist.head is old_tail
    assert playlist.tail is old_head
    assert playlist.current is current_before_reverse
    assert playlist.tail.next is None

    # Delete every remaining node; empty references must be None
    while playlist.head is not None:
        assert playlist.remove_song(playlist.head.data.song_id)

    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None
    assert playlist.size == 0


def test_doubly_playlist():
    a, b, c, _ = make_songs()
    playlist = DoublyLinkedPlaylist()

    assert playlist.add_song(a)
    assert playlist.add_song(b)
    assert playlist.add_song(c)

    # Forward and backward navigation
    assert playlist.current_song() is a
    assert playlist.next_song() is b
    assert playlist.next_song() is c
    assert playlist.next_song() is c  
    assert playlist.previous_song() is b
    assert playlist.previous_song() is a
    assert playlist.previous_song() is a  

    # Link consistency before deletion
    assert playlist.head.prev is None
    assert playlist.tail.next is None
    assert playlist.head.next.prev is playlist.head
    assert playlist.tail.prev.next is playlist.tail

    # Delete current middle node: successor becomes current
    playlist.current = playlist.head.next
    assert playlist.remove_song(2)
    assert playlist.current is playlist.tail
    assert playlist.size == 2
    assert playlist.total_duration() == 380
    assert playlist.head.next is playlist.tail
    assert playlist.tail.prev is playlist.head

    # Delete current tail: predecessor becomes current
    playlist.current = playlist.tail
    assert playlist.remove_song(3)
    assert playlist.current is playlist.head
    assert playlist.tail is playlist.head
    assert playlist.head.prev is None
    assert playlist.tail.next is None

    # Reverse a two-node list and verify both directions
    assert playlist.add_song(Song(9, "New", "Artist", "Album", 80))
    selected = playlist.current
    assert playlist.reverse_playlist()
    assert playlist.current is selected
    assert playlist.head.prev is None
    assert playlist.tail.next is None
    assert playlist.head.next.prev is playlist.head

    # Remove only remaining nodes
    assert playlist.remove_song(1)
    assert playlist.remove_song(9)
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None


def test_circular_playlist():
    a, b, c, _ = make_songs()
    playlist = CircularSinglyLinkedPlaylist()

    assert playlist.add_song(a)
    assert playlist.head is playlist.tail
    assert playlist.tail.next is playlist.head

    assert playlist.add_song(b)
    assert playlist.add_song(c)
    assert playlist.size == 3
    assert playlist.tail.next is playlist.head

    # Circular next navigation wraps from C to A
    assert playlist.next_song() is b
    assert playlist.next_song() is c
    assert playlist.next_song() is a

    # Traverse exactly size nodes and ensure traversal returns to start
    start = playlist.head
    cur = start
    visited = 0
    while True:
        visited += 1
        cur = cur.next
        if cur is start:
            break
        assert visited <= playlist.size
    assert visited == playlist.size

    # Insert at head and tail; circular link must remain correct
    new_head = Song(10, "New Head", "Artist", "Album", 50)
    new_tail = Song(11, "New Tail", "Artist", "Album", 70)
    assert playlist.insert_song(0, new_head)
    assert playlist.insert_song(playlist.size, new_tail)
    assert playlist.tail.next is playlist.head

    # Delete head
    assert playlist.remove_song(10)
    assert playlist.tail.next is playlist.head

    # Delete tail
    assert playlist.remove_song(11)
    assert playlist.tail.next is playlist.head

    # Reverse and retain current node
    selected = playlist.current
    assert playlist.reverse_playlist()
    assert playlist.current is selected
    assert playlist.tail.next is playlist.head

    # Delete selected node; circular successor becomes current
    selected_id = playlist.current.data.song_id
    expected_successor = playlist.current.next
    assert playlist.remove_song(selected_id)
    assert playlist.current is expected_successor
    assert playlist.tail.next is playlist.head

    # Remove until empty
    while playlist.head is not None:
        assert playlist.remove_song(playlist.head.data.song_id)

    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None
    assert playlist.size == 0


def test_invalid_song_data():
    try:
        Song(1, "Bad", "Artist", "Album", 0)
        assert False
    except ValueError:
        pass

    try:
        Song(2, "Bad", "Artist", "Album", -10)
        assert False
    except ValueError:
        pass

    try:
        Song(True, "Bad", "Artist", "Album", 30)
        assert False
    except ValueError:
        pass


if __name__ == "__main__":
    test_singly_playlist()
    test_doubly_playlist()
    test_circular_playlist()
    test_invalid_song_data()
    print("All playlist tests passed.")
