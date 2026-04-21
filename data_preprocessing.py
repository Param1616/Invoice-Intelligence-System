import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split


def load_vendor_invoice_data(db_path):
    import sqlite3
    import pandas as pd

    print("Connecting to DB:", db_path)

    conn = sqlite3.connect(str(db_path))

    # Test connection
    test = conn.execute("SELECT name FROM sqlite_master WHERE type='table';")
    print("Tables:", test.fetchall())

    # Load actual data
    df = pd.read_sql_query("SELECT * FROM vendor_invoice", conn)

    conn.close()
    return df


def prepare_features(df: pd.DataFrame):
    """
    Select features and target variable.
    """
    # Feature (input)
    X = df[["Dollars"]]
    
    # Target (output)
    y = df["Freight"]
    
    return X, y


def split_data(X, y, test_size=0.2, random_state=42):
    """
    Split dataset into training and testing sets.
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    
    return  train_test_split(
    X, y, test_size=test_size, random_state=random_state
    )
    