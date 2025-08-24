"""
Few-shot learning examples for the retail database Q&A system.

This module contains pre-defined question-answer pairs that help the AI model
understand the database structure and generate accurate SQL queries for retail
inventory questions.
"""

from typing import List, Dict, Any

# Few-shot examples for training the model on retail database queries
few_shots: List[Dict[str, Any]] = [
    {
        'Question': "How many t-shirts do we have left for Nike in XS size and white color?",
        'SQLQuery': "SELECT sum(stock_quantity) FROM t_shirts WHERE brand = 'Nike' AND color = 'White' AND size = 'XS'",
        'SQLResult': "Result of the SQL query",
        'Answer': "91"
    },
    {
        'Question': "How much is the total price of the inventory for all S-size t-shirts?",
        'SQLQuery': "SELECT SUM(price*stock_quantity) FROM t_shirts WHERE size = 'S'",
        'SQLResult': "Result of the SQL query",
        'Answer': "22292"
    },
    {
        'Question': "If we have to sell all the Levi's T-shirts today with discounts applied. How much revenue our store will generate (post discounts)?",
        'SQLQuery': """SELECT sum(a.total_amount * ((100-COALESCE(discounts.pct_discount,0))/100)) as total_revenue from
(select sum(price*stock_quantity) as total_amount, t_shirt_id from t_shirts where brand = 'Levi'
group by t_shirt_id) a left join discounts on a.t_shirt_id = discounts.t_shirt_id""",
        'SQLResult': "Result of the SQL query",
        'Answer': "16725.4"
    },
    {
        'Question': "If we have to sell all the Levi's T-shirts today. How much revenue our store will generate without discount?",
        'SQLQuery': "SELECT SUM(price * stock_quantity) FROM t_shirts WHERE brand = 'Levi'",
        'SQLResult': "Result of the SQL query",
        'Answer': "17462"
    },
    {
        'Question': "How many white color Levi's shirts do I have?",
        'SQLQuery': "SELECT sum(stock_quantity) FROM t_shirts WHERE brand = 'Levi' AND color = 'White'",
        'SQLResult': "Result of the SQL query",
        'Answer': "290"
    },
    {
        'Question': "How much sales amount will be generated if we sell all large size t-shirts today in Nike brand after discounts?",
        'SQLQuery': """SELECT sum(a.total_amount * ((100-COALESCE(discounts.pct_discount,0))/100)) as total_revenue from
(select sum(price*stock_quantity) as total_amount, t_shirt_id from t_shirts where brand = 'Nike' and size='L'
group by t_shirt_id) a left join discounts on a.t_shirt_id = discounts.t_shirt_id""",
        'SQLResult': "Result of the SQL query",
        'Answer': "290"
    }
]

def get_few_shots() -> List[Dict[str, Any]]:
    """
    Get the few-shot examples for the retail database.
    
    Returns:
        List[Dict[str, Any]]: List of few-shot examples containing questions,
                             SQL queries, results, and answers.
    """
    return few_shots

def validate_few_shots() -> bool:
    """
    Validate the structure of few-shot examples.
    
    Returns:
        bool: True if all examples have required fields, False otherwise.
    """
    required_fields = {'Question', 'SQLQuery', 'SQLResult', 'Answer'}
    
    for i, example in enumerate(few_shots):
        if not isinstance(example, dict):
            print(f"Example {i} is not a dictionary")
            return False
        
        example_fields = set(example.keys())
        if not required_fields.issubset(example_fields):
            missing_fields = required_fields - example_fields
            print(f"Example {i} missing fields: {missing_fields}")
            return False
    
    return True

if __name__ == "__main__":
    # Validate examples when run directly
    if validate_few_shots():
        print(f"✅ All {len(few_shots)} few-shot examples are valid")
        print("\nExample questions:")
        for i, example in enumerate(few_shots, 1):
            print(f"{i}. {example['Question']}")
    else:
        print("❌ Some few-shot examples are invalid")
