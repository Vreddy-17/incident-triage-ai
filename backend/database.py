import pandas as pd

def load_tickets():
    data = pd.read_csv("../data/tickets.csv")
    return data