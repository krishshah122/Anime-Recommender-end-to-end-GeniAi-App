import pandas as pd
class AnimeData:
    def __init__(self,orignal_csv:str,proc_csv:str):
        self.orignal_csv=orignal_csv
        self.proc_csv=proc_csv
    def loadnproc(self):
        df=pd.read_csv(self.orignal_csv,encoding='utf-8',on_bad_lines='skip').dropna()
        required_cols={'Name','Genres','sypnopsis'}
        missing=required_cols-set(df.columns)
        if missing:
            raise ValueError("missing columns")
        df['combined_info']=("Title"+df['Name']+"Overview"+df['sypnopsis']+"Genre"+df['Genres'])
        df[['combined_info']].to_csv(self.proc_csv,index=False,encoding='utf-8')
        return self.proc_csv
    