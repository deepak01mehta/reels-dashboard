import pandas as pd

def load_data():
    df = pd.read_csv('data/reels.csv')


    #faltu columns hataya hun idhar 

    df = df.drop(columns=[
        'Post ID' , 'Account ID','Account username','Account name',
        'Post type', 'Data comment', 'Date'


    ])

    df = df.rename(columns={
        'Description': 'caption',
        'Duration (sec)' : 'duration',
        'Publish time' : 'time',
        'Permalink' : 'link',
        
    })


    df.columns = df.columns.str.lower()




    df["time"] = pd.to_datetime(df["time"], format= "%m/%d/%Y %H:%M")

    df["time"] = (df['time']
                  .dt.tz_localize("America/Los_Angeles")
                  .dt.tz_convert("Asia/kolkata"))


    df['month'] = df['time'].dt.strftime("%Y-%m")

    df['hour'] = df['time'].dt.hour

    df['share_rate'] = (df['shares'] / df['views']*1000).round(1)

    df['save_rate'] = (df['saves'] / df['views']*1000).round(1)

    df['title'] = df['caption'].str.split("\n").str[0].str[:60]

    

    return df


if __name__ == "__main__":
    df = load_data()

    print(df.shape)
    print(df.columns.tolist())
    print(df.isnull().sum())

    print(df[['title','month','hour','share_rate','save_rate']].head())




