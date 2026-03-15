class StrIntMap:
    
    def __init__(self):
        self.capacity = 8
        self._size = 0
        self.buckets = [[[], []] for _ in range(self.capacity)]
    
    def _hash(self, key: str) -> int:
        return len(key) % self.capacity
    
    def put(self, key: str, value: int) -> None:
        index = self._hash(key)
        keys_list = self.buckets[index][0]
        values_list = self.buckets[index][1]
        
        for i in range(len(keys_list)):
            if keys_list[i] == key:
                values_list[i] = value
                return
        
        keys_list.append(key)
        values_list.append(value)
        self._size += 1
    
    def get(self, key: str):
        index = self._hash(key)
        keys_list = self.buckets[index][0]
        values_list = self.buckets[index][1]
        
        for i in range(len(keys_list)):
            if keys_list[i] == key:
                return values_list[i]
        return None
    
    def remove(self, key: str) -> None:
        index = self._hash(key)
        keys_list = self.buckets[index][0]
        values_list = self.buckets[index][1]
        
        for i in range(len(keys_list)):
            if keys_list[i] == key:
                del keys_list[i]
                del values_list[i]
                self._size -= 1
                return
    
    def contains(self, key: str) -> bool:
        return self.get(key) is not None
    
    def size(self) -> int:
        return self._size
    
    def keys(self) -> list:
        result = []
        for bucket in self.buckets:
            for key in bucket[0]:
                result.append(key)
        return result
    
    def rehash(self) -> None:
        all_pairs = []
        for bucket in self.buckets:
            keys_list = bucket[0]
            values_list = bucket[1]
            for i in range(len(keys_list)):
                all_pairs.append([keys_list[i], values_list[i]])
        
        self.capacity *= 2
        self.buckets = [[[], []] for _ in range(self.capacity)]
        self._size = 0
        
        for key, value in all_pairs:
            self.put(key, value)


def main():
    print("СОЗДАЁМ ХЕШ-ТАБЛИЦУ")
    m = StrIntMap()
    
    print("\nДОБАВЛЯЕМ ЭЛЕМЕНТЫ")
    m.put("cat", 10)
    m.put("dog", 7)
    m.put("mouse", 11)
    print(f"Размер: {m.size()}")
    print(f"Ключи: {m.keys()}")
    
    print("\nПОЛУЧАЕМ ЗНАЧЕНИЯ")
    print(f"cat: {m.get('cat')}")
    print(f"dog: {m.get('dog')}")
    print(f"mouse: {m.get('mouse')}")
    print(f"squirrel: {m.get('squirrel')}")
    
    print("\nПРОВЕРЯЕМ НАЛИЧИЕ")
    print(f"Есть cat? {m.contains('cat')}")
    print(f"Есть fish? {m.contains('fish')}")
    
    print("\nУДАЛЯЕМ dog")
    m.remove("dog")
    print(f"Ключи после удаления: {m.keys()}")
    print(f"Размер: {m.size()}")
    
    print("\nУВЕЛИЧИВАЕМ ТАБЛИЦУ")
    old_cap = m.capacity
    m.rehash()
    print(f"Ёмкость была {old_cap}, стала {m.capacity}")
    print(f"Ключи после перехеширования: {m.keys()}")
    print(f"Значения сохранились: cat={m.get('cat')}, mouse={m.get('mouse')}")


if __name__ == "__main__":
    main()
