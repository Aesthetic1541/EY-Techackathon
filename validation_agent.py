import pandas as pd

def validate_data(file_path="providers.csv"):
    df = pd.read_csv(file_path)

    # Add new columns to store results
    df["Phone_Valid"] = df["Phone"].apply(lambda x: "Yes" if x != "000-000-0000" else "No")
    df["License_Valid"] = df["License"].apply(lambda x: "Yes" if pd.notnull(x) and len(str(x)) > 3 else "No")
    df["Address_Valid"] = df["Address"].apply(lambda x: "Yes" if x.lower() != "unknown" else "No")

    # Confidence score (just a simple average for now)
    df["Confidence_Score"] = (
        (df["Phone_Valid"].eq("Yes").astype(int)
         + df["License_Valid"].eq("Yes").astype(int)
         + df["Address_Valid"].eq("Yes").astype(int)) / 3
    ) * 100

    # Save results
    df.to_csv("validated_providers.csv", index=False)
    print("✅ Validation completed! File saved as 'validated_providers.csv'")
    print(df.head())

if __name__ == "__main__":
    validate_data()
