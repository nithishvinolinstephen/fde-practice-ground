#create a pydantic class for amazon product data. amount should be integer and greater than 0, quantity should be integer and greater than 0, review_count should be integer and between 1 and 5, description should be string and not empty
from pydantic import BaseModel, Field

class AmazonProduct(BaseModel):
    product_id : int
    amount : int = Field(gt=0)
    quantity : int = Field(gt=0)
    review_count : int = Field(ge=1, le=5)
    description : str = Field(min_length=1)

#Test for good data and bad data 
good_data = [{
    "product_id": 12345,
    "amount": 100,
    "quantity": 10,
    "review_count": 4,
    "description": "A great product!"
},{
    "product_id": 67890,
    "amount": 200,
    "quantity": 5,
    "review_count": 5,
    "description": "Another great product!"
}]

bad_data = [{
    "product_id": "not_a_number",
    "amount": "12345",
    "quantity": 230,  
    "review_count": 6,  # Invalid rating
    "description": "A great product!"
},{
    "product_id": 67890,
    "amount": -200, # Invalid amount
    "quantity": 5,
    "review_count": 5,
    "description": "Another great product!"
},{
    "product_id": 11111,
    "amount": 150,
    "quantity": 8,
    "review_count": 4,
    "description": "A good product!"
}]
print("Testing good data:")
for data in good_data:
    try:
        product = AmazonProduct(**data)
        print(f"  Valid: {product.product_id}")
    except Exception as e:
        print(f"  Invalid: {data['product_id']} - {e}")

print("Testing bad data:")
for data in bad_data:
    try:
        product = AmazonProduct(**data)
        print(f"  Valid: {product.product_id}")
    except Exception as e:
        print(f"  Invalid: {data['product_id']} - {e}")