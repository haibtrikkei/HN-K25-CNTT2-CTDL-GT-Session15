class SanPham:
    def __init__(self, id, name, producer):
        self._id = id
        self._name = name
        self._producer = producer

class HashTable:
    def __init__(self, capacity):
        self._capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self._size = 0


    def _index(self, key):
        value = 0
        for ch in key:
            value = value * 31 + ord(ch)
        return value % self._capacity

    def put_id(self, value: SanPham):
        bucket = self.buckets[self._index(value._id)]

        for sp in bucket:
            if sp._id == value._id:
                sp = value
                return
        bucket.append(value)
        self._size += 1

    def get_id(self, id):
        bucket = self.buckets[self._index(id)]

        for sp in bucket:
            if sp._id == id:
                return sp
        return None


    def put_name(self, value: SanPham):
            bucket = self.buckets[self._index(value._name)]
    
            for sp in bucket:
                if sp._name == value._name:
                    sp = value
                    return
            bucket.append(value)
            self._size += 1
    
    def get_name(self, name):
            bucket = self.buckets[self._index(name)]
    
            for sp in bucket:
                if sp._name == name:
                    return sp
            return None

    def put_producer(self, value: SanPham):
                bucket = self.buckets[self._index(value._producer)]
        
                for sp in bucket:
                    if sp._producer == value._producer:
                        sp = value
                        return
                bucket.append(value)
                self._size += 1
        
    def get_producer(self, producer):
                bucket = self.buckets[self._index(producer)]
        
                for sp in bucket:
                    if sp._producer == producer:
                        return sp
                return None


# Test:
sp1 = SanPham("sp01","Tivi","Toshiba")
sp2 = SanPham("sp02","Tủ lạnh","Sam Sung")
sp3 = SanPham("sp03","Điều hòa","Fujiki")
sp4 = SanPham("sp04","Máy giặt","Electrolux")
sp5 = SanPham("sp05","Bàn là","Cookue")

ds_id = HashTable(10)
ds_id.put_id(sp1)
ds_id.put_id(sp2)
ds_id.put_id(sp3)
ds_id.put_id(sp4)
ds_id.put_id(sp5)

result1 = ds_id.get_id("sp01")

if result1 is not None:
     print(f"Tìm thấy: Mã sản phẩm {result1._id} - Tên sản phẩm {result1._name} - Nhà sản xuất: {result1._producer}")
else:
     print(f"Không tìm thấy sản phẩm nào")

ds_name = HashTable(10)
ds_name.put_name(sp1)
ds_name.put_name(sp2)
ds_name.put_name(sp3)
ds_name.put_name(sp4)
ds_name.put_name(sp5)

result2 = ds_name.get_name("Bàn là")

if result2 is not None:
     print(f"Tìm thấy: Mã sản phẩm {result2._id} - Tên sản phẩm {result2._name} - Nhà sản xuất: {result2._producer}")
else:
     print(f"Không tìm thấy sản phẩm nào")