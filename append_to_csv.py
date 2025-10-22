import pandas as pd
import os 

def appendToCsv(file_path, data):
    df_new = pd.DataFrame([data])
    if os.path.isfile(file_path):
        df_exiting = pd.read_csv(file_path)
        df_combined = pd.concat([df_exiting, df_new], ignore_index=True)
    else:
        df_combined = df_new
    df_combined.to_csv(file_path, index=False) 

    