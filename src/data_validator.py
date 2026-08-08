import pandas as pd

class DataValidator:
    def __init__(self, df):
        self.df = df
        self.validation_results = []
        
    def validate(self):
        # Rule 1: Quantity must be greater than 0
        if "Quantity" in self.df.columns:
            invalid_qty = (self.df["Quantity"] <= 0).sum()
            self.validation_results.append({
                "Rule": "Quantity > 0",
                "Violations": invalid_qty,
                "Status": "Passed" if invalid_qty == 0 else "Failed"
            })
            
        # Rule 2: UnitPrice must be greater than 0
        if "UnitPrice" in self.df.columns:
            invalid_price = (self.df["UnitPrice"] < 0).sum()
            self.validation_results.append({
                "Rule": "UnitPrice >= 0",
                "Violations": invalid_price,
                "Status": "Passed" if invalid_price == 0 else "Failed"
            })
            
        # Rule 3: Discount must be between 0 and 100%
        if "Discount" in self.df.columns:
            invalid_disc = ((self.df["Discount"] < 0) | (self.df["Discount"] > 100)).sum()
            self.validation_results.append({
                "Rule": "0 <= Discount <= 100",
                "Violations": invalid_disc,
                "Status": "Passed" if invalid_disc == 0 else "Failed"
            })
            
        # Rule 4: Sales should not be negative
        if "Sales" in self.df.columns:
            invalid_sales = (self.df["Sales"] < 0).sum()
            self.validation_results.append({
                "Rule": "Sales >= 0",
                "Violations": invalid_sales,
                "Status": "Passed" if invalid_sales == 0 else "Failed"
            })
            
        # Rule 5: OrderID should not be empty
        if "OrderID" in self.df.columns:
            invalid_id = self.df["OrderID"].isnull().sum()
            self.validation_results.append({
                "Rule": "OrderID is not empty",
                "Violations": invalid_id,
                "Status": "Passed" if invalid_id == 0 else "Failed"
            })
            
        return pd.DataFrame(self.validation_results)
