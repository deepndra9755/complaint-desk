from pydantic import BaseModel,Field
from typing import Literal

class Csv_Loaded(BaseModel):
    ComplaintID: str = Field(pattern=r"^C\d{3}$", description="Must start with C followed by exactly 3 digits")
    CustomerID: str = Field(pattern=r"^SB\d{4}$",description="Must start with SB followed by exactly 4 digits")
    Channel: Literal["app", "branch", "email", "phone"]
    text: str = Field(min_length=10, description="Complaint text must contain at least 10 characters")


class LLM_Response(BaseModel):
    category: Literal["Card","Loan","Account","Digital"]
    urgency: Literal["high", "low", "medium"]
    reason: str = Field(min_length=1, max_length=200)
    