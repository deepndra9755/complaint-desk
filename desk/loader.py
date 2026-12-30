import pandas as pd
from pydantic import ValidationError
import model


def loader():
    correct_values = []
    failed_values = []

    try:
        df = pd.read_csv("data/complaints.csv")

        for index, row in enumerate(
            df.to_dict(orient="records"), start=2):
            try:
                complaint_obj = model.Csv_Loaded(
                    ComplaintID=row["ComplaintID"],
                    CustomerID=row["CustomerID"],
                    Channel=row["Channel"],
                    text=row["Complaint"]
                )

                correct_values.append(complaint_obj)

            except ValidationError as ve:
                failed_values.append({
                    "row": index,
                    "data": row,
                    "error": ve.errors()
                })

        return correct_values, failed_values

    except FileNotFoundError:
        print("Complaint CSV file not found.")
        return [], []


if __name__ == "__main__":
    correct, failed = loader()

    print("Total valid:", len(correct))
    print("Total invalid:", len(failed))