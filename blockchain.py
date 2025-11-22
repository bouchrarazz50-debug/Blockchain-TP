import hashlib
import time
import json

class Block:
    def __init__(self, index, timestamp, data, previous_hash):
         self.index = index
         self.timestamp = timestamp
         self.data = data
         self.previous_hash = previous_hash
         self.nonce = 0  
         self.hash = self.compute_hash() 
    def compute_hash(self):
        
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
        }, sort_keys=True).encode()

        
        return hashlib.sha256(block_string).hexdigest()     
    
class Blockchain:
    def __init__(self, difficulty=1):
        self.difficulty = difficulty  # عدد الأصفار المطلوب في بداية الهاش
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(
          index=0,
          timestamp=time.time(),
          data="Genesis Block",
          previous_hash="0"
        )

        genesis_block = self.proof_of_work(genesis_block)
        self.chain.append(genesis_block)



    
    @property
    def last_block(self):
        return self.chain[-1]

    def proof_of_work(self, block):
         prefix_str = "0" * self.difficulty  # مثال: "00" لو difficulty = 2
         while True:
            hash_result = block.compute_hash()
            # شرط الصعوبة: الهاش لازم يبدأ بـ prefix
            if hash_result.startswith(prefix_str):
                block.hash = hash_result  # نخزن الهاش اللي حقق الشرط
                return block
            else:
                block.nonce += 1 
    
    def add_block(self, data):
        new_block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            data=data,
            previous_hash=self.last_block.hash
        )
        mined_block = self.proof_of_work(new_block)  # تعدين
        self.chain.append(mined_block)

    def is_chain_valid(self):
         prefix_str = "0" * self.difficulty

         for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]

            # 1) previous_hash لازم يساوي hash البلوك اللي قبله
            if current.previous_hash != previous.hash:
                print("❌ Previous hash mismatch at block", i)
                return False

            # 2) صعوبة التعدين
            if not current.hash.startswith(prefix_str):
                print("❌ Difficulty rule broken at block", i)
                return False

            # 3) إعادة حساب الهاش
            if current.compute_hash() != current.hash:
                print("❌ Hash recomputation mismatch at block", i)
                return False

         return True
       
def print_chain(blockchain):
         for block in blockchain.chain:
          print("-" * 40)
          print(f"Index: {block.index}")
          print(f"Timestamp: {block.timestamp}")
          print(f"Data: {block.data}")
          print(f"Previous Hash: {block.previous_hash}")
          print(f"Nonce: {block.nonce}")
          print(f"Hash: {block.hash}")

if __name__ == "__main__":
    # نختار صعوبة 2 (يعني الهاش يبدأ بـ "00")
    my_blockchain = Blockchain(difficulty=2)

    # نضيف بعض البلوكات
    my_blockchain.add_block("First block data")
    my_blockchain.add_block("Second block data")
    my_blockchain.add_block("Third block data")

    print("=== Full Chain ===")
    print_chain(my_blockchain)

    print("\nIs chain valid?", my_blockchain.is_chain_valid())

    # 🔴 تمثيل التلاعب (tampering)
    my_blockchain.chain[1].data = "Tampered data"
    print("\nAfter tampering...")
    print("Is chain valid?", my_blockchain.is_chain_valid())
