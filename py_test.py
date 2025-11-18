class TransactionProcessor():
    def __init__(self):
          self.balance = 1000
   
    def get_log(self,transaction):
          for i in transaction:
            if i["type"] == "deposit":
                return "successful deposit a money" 
            elif  i["type"] == "withdrawal":
                if i["amount"] > self.balance:
                    return "not enough money in bank acccount"
                return "successful withdraw a money"
            else:
                return "error: not recognize activity" 
    
    def process_transaction(self, transaction):
          for i in transaction:
                if i["type"] == "deposit":
                        self.balance += i["amount"]
                        print(TransactionProcessor.get_log(self,transaction))
                        
                elif i["type"] == "withdrawal":
                        if i["amount"] > self.balance:
                            print(TransactionProcessor.get_log(self,transaction))
                            raise ValueError("Insufficient money for withdrawal")
                        self.balance -= i["amount"]
                        print(TransactionProcessor.get_log(self,transaction))
                else:
                        print(TransactionProcessor.get_log(self,transaction))
                        raise ValueError("error: not recognize activity")
            
    
    def get_balance(self):
          return self.balance  
    
    
    
       
          
        

TransactionProcessorInstance = TransactionProcessor()
transactions = [{"id": 1, "type": "deposit", "amount": 200},
                        {"id": 2, "type": "withdrawal", "amount": 50},
                        {"id": 3, "type": "deposit", "amount": 100},
                        {"id": 4, "type": "withdrawal", "amount": 500}] # should fail, notenough balance
TransactionProcessorInstance.process_transaction(transactions)
