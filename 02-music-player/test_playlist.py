from playlist import Song, SinglyPlaylist, DoublyPlaylist, CircularPlaylist

def make(playlist_type):
    new_list = playlist_type()
    new_list.add_song(Song(1, "A", "X", "Y", 180))
    new_list.add_song(Song(2, "B", "X", "Y", 240))
    new_list.add_song(Song(3, "C", "X", "Y", 200))
    return new_list

for playlist_type in (SinglyPlaylist, DoublyPlaylist, CircularPlaylist):
    test_list = make(playlist_type)
    assert test_list.size == 3
    assert test_list.total_duration() == 620
    assert test_list.current_song().title == "A"

    test_list.add_song(Song(1, "Dup", "X", "Y", 100))
    assert test_list.size == 3

    assert len(test_list.search_song("a")) == 1
    assert test_list.search_song("zzz") == []

    test_list.insert_song(9, Song(7, "E", "X", "Y", 100))
    assert test_list.size == 3
    test_list.remove_song(99)
    assert test_list.size == 3

    test_list.next_song()
    test_list.remove_song(2)
    assert test_list.current_song().title == "C"
    assert test_list.total_duration() == 380

    test_list.reverse_playlist()
    assert test_list.head.song.title == "C"
    assert test_list.current_song().title == "C"

    test_list.remove_song(1)
    test_list.remove_song(3)
    assert test_list.head is None
    assert test_list.tail is None
    assert test_list.current is None

    print(playlist_type.__name__, "passed")


# singly: next_song at the last song stays on the last song
test_1 = make(SinglyPlaylist)
test_1.next_song(); test_1.next_song(); test_1.next_song()
assert test_1.current_song().title == "C"

# doubly: previous_song at the start stays put, then moves back and forth
test_2 = make(DoublyPlaylist)
assert test_2.previous_song().title == "A"
test_2.next_song(); test_2.next_song()
assert test_2.previous_song().title == "B"


# circular: next_song at the last song wraps around to the first
test_3 = make(CircularPlaylist)
test_3.next_song(); test_3.next_song()
assert test_3.next_song().title == "A"

# circular: tail links back to head, and walking size steps ends back at head
test_3 = make(CircularPlaylist)
assert test_3.tail.next is test_3.head
node = test_3.head
for i in range(test_3.size):
    node = node.next
assert node is test_3.head
print("Tests passed successfully")