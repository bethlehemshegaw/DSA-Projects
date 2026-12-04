# Music Playlist Engine — Project Report

## 1. Introduction

The Music Playlist Engine is a Python program developed to demonstrate the implementation and use of linked lists. It manages song information and simulates moving through a playlist. The project implements three data structures: singly linked list, doubly linked list, and circular singly linked list.

The program focuses on node creation, pointer/reference updates, insertion, deletion, searching, traversal, navigation, and reversal. It does not play audio or provide a graphical user interface.

## 2. Objectives

### General objective

To design and implement a music playlist management engine using singly, doubly, and circular singly linked lists.

### Specific objectives

- Create a song object containing an ID, title, artist, album, and duration.
- Implement linked-list nodes and maintain head, tail, and current references.
- Perform insertion, deletion, searching, traversal, and reversal.
- Simulate next and previous navigation where supported.
- Maintain correct links for empty, single-node, and multi-node playlists.
- Compare the time and space costs of the three structures.

## 3. Data structures and design

### 3.1 Song class

Each song stores five fields:

- `song_id`: an integer or string that must be unique within a playlist.
- `title`: the song title.
- `artist`: the artist.
- `album`: the album.
- `duration`: a positive integer in seconds.

Duplicate titles are allowed. Duplicate IDs in the same playlist are rejected.

### 3.2 Singly linked list

Each node contains `data` and `next`. The playlist maintains `head`, `tail`, `current`, and `size`.

Diagram:

```text
head                                      tail
  |                                         |
  v                                         v
[Song A | next] -> [Song B | next] -> [Song C | None]
```

The `next` reference connects a node to the following node. The last node points to `None`. Navigation is forward only.

### 3.3 Doubly linked list

Each node contains `data`, `prev`, and `next`.

Diagram:

```text
None <- [A] <-> [B] <-> [C] -> None
         ^                 ^
        head              tail
```

The `prev` reference points to the previous node, while `next` points to the following node. This supports both forward and backward navigation. When links are changed, both directions must remain consistent.

### 3.4 Circular singly linked list

Each node contains `data` and `next`. The last node points back to the first node.

Diagram:

```text
       +--------------------------------+
       |                                |
       v                                |
head -> [Song A] -> [Song B] -> [Song C] 
                                  tail
```

The circular connection is maintained by setting `tail.next = head`. Traversal must stop after visiting each node once; otherwise, it would continue indefinitely.

## 4. Implemented operations

| Operation | Description |
|---|---|
| Add | Inserts a new song at the end |
| Insert | Inserts a song at a specified zero-based position |
| Remove | Finds a song by ID and unlinks its node |
| Search | Returns all exact title matches without considering letter case |
| Current | Returns the selected song |
| Next | Advances to the next node |
| Previous | Moves to the previous node in the doubly linked list |
| Display | Traverses and displays the playlist |
| Total duration | Adds the duration of every song |
| Reverse | Reverses node connections without swapping song records |

### Current-song handling

The first song inserted becomes the current song. Inserting later songs does not change the current selection. Reversing the playlist also preserves the selected node.

When the current song is deleted, the next song is selected if it exists. If the deleted song was the last node in a linear playlist, the previous node is selected. In a circular playlist, the circular successor is selected. Deleting the only node makes the playlist empty and clears all three references.

## 5. Complexity analysis

Let `n` be the number of songs and `k` the number of matching songs returned by a search. The analysis assumes that following or updating a node reference takes O(1) time.

| Operation | Singly | Doubly | Circular singly |
|---|---:|---:|---:|
| Add song | O(n) | O(n) | O(n) |
| Insert at position | O(n) | O(n) | O(n) |
| Remove by ID | O(n) | O(n) | O(n) |
| Search by title | O(n) | O(n) | O(n) |
| Current song | O(1) | O(1) | O(1) |
| Next song | O(1) | O(1) | O(1) |
| Previous song | Not supported | O(1) | Not supported |
| Display playlist | O(n) | O(n) | O(n) |
| Total duration | O(n) | O(n) | O(n) |
| Reverse playlist | O(n) | O(n) | O(n) |

**Why add is O(n) in this implementation:** before insertion, the program checks the playlist to reject a duplicate song ID. This validation requires a traversal. The actual append operation with a maintained tail reference is O(1).

**Space considerations:**

- Singly and circular singly linked nodes store one link reference (`next`).
- Doubly linked nodes store two link references (`prev` and `next`), so they require more link storage per node.
- Reversal changes node references in place and uses O(1) auxiliary space.
- Search uses O(k) space for the returned matches.
- Display creates output text proportional to the number of songs.

## 6. Testing and results

The program includes a demonstration and assertions for the main operations. A separate `test_playlist.py` file checks the structures and edge cases.

Tests cover:

- Adding songs and selecting the first song as current.
- Inserting at the beginning, middle, and end.
- Rejecting duplicate IDs and invalid positions.
- Searching titles without case sensitivity and allowing duplicate titles.
- Removing head, middle, tail, current, and only nodes.
- Correctly updating the current song after deletion.
- Forward and backward navigation boundaries.
- Circular navigation from the tail back to the head.
- Maintaining `tail.next = head` in the circular list.
- Reversing all three structures while preserving the selected node.
- Empty and one-node playlists.
- Positive duration validation and total duration calculation.
- Circular traversal visiting each node exactly once.

The demonstration uses three songs:

| Song | Duration |
|---|---:|
| Song A | 180 seconds |
| Song B | 240 seconds |
| Song C | 200 seconds |
| **Total** | **620 seconds** |

After deleting Song B, the remaining duration is 180 + 200 = 380 seconds. Reversing the remaining playlist changes the order but does not change the selected song node.

## 7. Conclusion

The project demonstrates how different linked-list structures can be used to manage a playlist. A singly linked list is suitable for forward navigation with relatively low node overhead. A doubly linked list supports both forward and backward navigation but stores an additional reference in every node. A circular singly linked list supports continuous forward navigation by connecting the tail to the head.

The implementation also demonstrates why pointer updates and boundary conditions are important. Correctly maintaining `head`, `tail`, `current`, and node links ensures that insertion, deletion, navigation, and reversal work for empty, single-node, and multi-node playlists.
