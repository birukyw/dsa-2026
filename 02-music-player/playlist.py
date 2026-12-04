class Song:
    def __init__(self, song_id, title, artist, album, duration):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        if type(self.duration) != int:
            raise ValueError("Invalid duration")
        if self.duration<=0:
            raise ValueError("Invalid duration")

    def __str__(self):
        return f"[{self.song_id}] {self.title} - {self.artist} ({self.duration}s)"

class SinglyNode:
    def __init__(self, song):
        self.song = song
        self.next = None

class SinglyPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
        
    def add_song(self, song):
        check = self.head
        while check is not None:
            if check.song.song_id == song.song_id:
                print(f"rejected: duplicate ID {song.song_id}")
                return
            check = check.next
        node = SinglyNode(song)
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
        else:
            self.tail.next = node
            self.tail = node
        self.size = self.size + 1

    def display_playlist(self):
        node = self.head
        while node is not None:
            if node is self.current:
                print(">", node.song)
            else:
                print(node.song)
            node = node.next

    def total_duration(self):
        total = 0
        node = self.head
        while node is not None:
            total = total + node.song.duration
            node = node.next
        return total
    
    def current_song(self):
        if self.current is None:
            return None
        return self.current.song
    
    def next_song(self):
        if self.current is None:
            print("playlist is empty")
            return None
        if self.current.next is None:
            print("end of playlist")
            return self.current.song
        self.current = self.current.next
        return self.current.song
    
    def search_song(self, title):
        results = []
        node = self.head
        while node is not None:
            if node.song.title.lower() == title.lower():
                results.append(node.song)
            node = node.next
        return results
    
    def remove_song(self, song_id):
        if self.head is None:
            print("playlist is empty")
            return
        prev = None
        node = self.head
        while node is not None and node.song.song_id != song_id:
            prev = node
            node = node.next
        if node is None:
            print(f"song ID {song_id} not found")
            return
        if node is self.current:
            if node.next is not None:
                self.current = node.next
            else:
                self.current = prev
        if prev is None:
            self.head = node.next
        else:
            prev.next = node.next
        if node is self.tail:
            self.tail = prev
        self.size = self.size - 1

    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            print(f"rejected: position {position} out of range")
            return
        if position == self.size:
            self.add_song(song)
            return
        check = self.head
        while check is not None:
            if check.song.song_id == song.song_id:
                print(f"rejected: duplicate ID {song.song_id}")
                return
            check = check.next
        node = SinglyNode(song)
        if position == 0:
            node.next = self.head
            self.head = node
        else:
            prev = self.head
            for i in range(position - 1):
                prev = prev.next
            node.next = prev.next
            prev.next = node
        self.size = self.size + 1

    def reverse_playlist(self):
        prev = None
        node = self.head
        while node is not None:
            next_node = node.next
            node.next = prev
            prev = node
            node = next_node
        self.tail = self.head
        self.head = prev



class DoublyNode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None

class DoublyPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def add_song(self, song):
        check = self.head
        while check is not None:
            if check.song.song_id == song.song_id:
                print(f"rejected: duplicate ID {song.song_id}")
                return
            check = check.next
        node = DoublyNode(song)
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
        else:
            node.prev = self.tail
            self.tail.next = node
            node.next = None
            self.tail = node
        self.size = self.size + 1

    def display_playlist(self):
        node = self.head
        while node is not None:
            if node is self.current:
                print(">", node.song)
            else:
                print(node.song)
            node = node.next

    def total_duration(self):
        total = 0
        node = self.head
        while node is not None:
            total = total + node.song.duration
            node = node.next
        return total
    
    def current_song(self):
        if self.current is None:
            return None
        return self.current.song
    
    def next_song(self):
        if self.current is None:
            print("playlist is empty")
            return None
        if self.current.next is None:
            print("end of playlist")
            return self.current.song
        self.current = self.current.next
        return self.current.song
    
    def previous_song(self):
        if self.current is None:
            print("playlist is empty")
            return None
        if self.current.prev is None:
            print("start of playlist")
            return self.current.song
        self.current = self.current.prev
        return self.current.song
    
    def search_song(self, title):
        results = []
        node = self.head
        while node is not None:
            if node.song.title.lower() == title.lower():
                results.append(node.song)
            node = node.next
        return results
    
    def remove_song(self, song_id):
        if self.head is None:
            print("playlist is empty")
            return
        prev = None
        node = self.head
        while node is not None and node.song.song_id != song_id:
            prev = node
            node = node.next
        if node is None:
            print(f"song ID {song_id} not found")
            return
        if node is self.current:
            if node.next is not None:
                self.current = node.next
            else:
                self.current = prev
        if prev is None:
            self.head = node.next
        else:
            prev.next = node.next
        if node.next is not None:
            node.next.prev = prev
        if node is self.tail:
            self.tail = prev
        self.size = self.size - 1

    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            print(f"rejected: position {position} out of range")
            return
        if position == self.size:
            self.add_song(song)
            return
        check = self.head
        while check is not None:
            if check.song.song_id == song.song_id:
                print(f"rejected: duplicate ID {song.song_id}")
                return
            check = check.next
        node = DoublyNode(song)
        if position == 0:
            node.next = self.head
            self.head.prev = node
            self.head = node
        else:
            prev = self.head
            for i in range(position - 1):
                prev = prev.next 
            node.next = prev.next
            node.prev = prev
            prev.next.prev = node
            prev.next = node
        self.size = self.size + 1

    def reverse_playlist(self):
        node = self.head
        while node is not None:
            next_node = node.next
            node.next = node.prev
            node.prev = next_node
            node = next_node
        old_head = self.head
        self.head = self.tail
        self.tail = old_head



class CircularPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def add_song(self, song):
        check = self.head
        for i in range(self.size):
            if check.song.song_id == song.song_id:
                print(f"rejected: duplicate ID {song.song_id}")
                return
            check = check.next
        node = SinglyNode(song)
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
        else:
            self.tail.next = node
            self.tail = node
        self.tail.next = self.head
        self.size = self.size + 1

    def display_playlist(self):
        node = self.head
        for i in range(self.size):
            if node is self.current:
                print(">", node.song)
            else:
                print(node.song)
            node = node.next

    def total_duration(self):
        total = 0
        node = self.head
        for i in range(self.size):
            total = total + node.song.duration
            node = node.next
        return total
    
    def current_song(self):
        if self.current is None:
            return None
        return self.current.song
    
    def next_song(self):
        if self.current is None:
            print("playlist is empty")
            return None
        self.current = self.current.next
        return self.current.song
    
    def search_song(self, title):
        results = []
        node = self.head
        for i in range(self.size):
            if node.song.title.lower() == title.lower():
                results.append(node.song)
            node = node.next
        return results
    
    def remove_song(self, song_id):
        if self.head is None:
            print("playlist is empty")
            return
        prev = self.tail
        node = self.head
        found = False
        for i in range(self.size):
            if node.song.song_id == song_id:
                found = True
                break
            prev = node
            node = node.next
        if not found:
            print(f"song ID {song_id} not found")
            return
        if self.size == 1:
            self.head = None
            self.tail = None
            self.current = None
            self.size = 0
            return
        if node is self.current:
            self.current = node.next
        prev.next = node.next
        if node is self.head:
            self.head = node.next
        if node is self.tail:
            self.tail = prev
        self.size = self.size - 1

    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            print(f"rejected: position {position} out of range")
            return
        if position == self.size:
            self.add_song(song)
            return
        check = self.head
        for i in range(self.size):
            if check.song.song_id == song.song_id:
                print(f"rejected: duplicate ID {song.song_id}")
                return
            check = check.next
        node = SinglyNode(song)
        if position == 0:
            node.next = self.head
            self.head = node
            self.tail.next = self.head
        else:
            prev = self.head
            for i in range(position - 1):
                prev = prev.next
            node.next = prev.next
            prev.next = node
        self.size = self.size + 1

    def reverse_playlist(self):
        prev = self.tail
        node = self.head
        for i in range(self.size):
            next_node = node.next
            node.next = prev
            prev = node
            node = next_node
        self.tail = self.head
        self.head = prev




