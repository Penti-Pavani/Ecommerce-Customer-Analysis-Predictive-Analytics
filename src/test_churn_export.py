
import sys
from pathlib import Path

# Add project root to Python search path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from models.churn_predictor import score

# Sample customer details
customer = [
    16,
    4900.97,
    2938,
    22,
    306.310625
]

# Generate prediction scores
result = score(customer)

print("Model output:", result)

predicted_class = max(
    range(len(result)),
    key=lambda i: result[i]
)

if predicted_class == 1:
    print("Prediction: Customer may churn")
else:
    print("Prediction: Customer may not churn")