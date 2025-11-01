import pandas as pd


class AnimeDataLoader: 
    def __init__(self, original_csv:str, processed_csv:str):
        self.original_csv = original_csv
        self.processed_csv = processed_csv

    def load_and_process(self):
        #csv-Datei einlesen und fehlende Werte entfernen, bestimmte Spalten prüfen
        df = pd.read_csv(self.original_csv, encoding='utf-8', on_bad_lines='skip').dropna()
        required_cols = {"Name", "Genres", "synopsis"}
        # üerprüfen ob erforderliche Spalten fehlen
        missing = required_cols - set(df.columns) 
        
        if missing: 
            # Falls Spalten fehlen, Fehler auslösen
            raise ValueError("Pflichtspalten fehlen")
        
        # Kombinierte Infos in Form von Title: Name ... Genres: jeweilige Genres etc. 
        df['combined_info']=("Title"+ df["Name"] + "...Overview: " +df["synopsis"] + "Genres : " + df["Genres"])

        # Kombinierte Infos in neue CSV-Datei speichern 
        df[['combined_info']].to_csv(self.processed_csv, index=False, encoding='utf-8')
        return self.processed_csv 
    
        
