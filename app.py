from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)
DATABASE = "database.csv"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    df_new = pd.read_csv(file)
    
    if os.path.exists(DATABASE):
        df_existing = pd.read_csv(DATABASE)
        combined = pd.concat([df_existing, df_new]).drop_duplicates(keep='first')
        new_rows = len(combined) - len(df_existing)
        combined.to_csv(DATABASE, index=False)
    else:
        df_new.drop_duplicates().to_csv(DATABASE, index=False)
        new_rows = len(df_new)
    
    removed = len(df_new) - new_rows
    return f"<h2>Success!</h2> <p>{new_rows} new unique rows added.</p> <p>{removed} duplicates removed.</p> <a href='/'>Upload Again</a>"

if __name__ == '__main__':
    app.run(debug=True)