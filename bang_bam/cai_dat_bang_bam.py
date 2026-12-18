class HashTable:
    def __init__(self, capacity):
        self._capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        value = 0
        for ch in key:
            value = value*31 + ord(ch)
        return value % self._capacity

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]

        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self._size += 1

    def get(self, key, default = None):
        bucket = self.buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return default

# Test
list = HashTable(10)
list.put("sv01","Nguyễn Hoàng Anh")
list.put("sv02","Trần Đức Nam")
list.put("sv03","Lê Thanh Hòa")

id = "sv05"
name = list.get(id)
if name is not None:
    print(f"Tìm thấy sinh viên có mã {id}: ",name)
else:
    print(f"Không tìm thấy sinh viên có mã {id}")